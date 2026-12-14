import tempfile
import unittest
from pathlib import Path

from aoe4_mcp.telemetry import read_scar


class TelemetryTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.log = self.root / "session" / "scarlog.txt"
        self.log.parent.mkdir()

    def test_last_complete_and_private(self):
        self.log.write_bytes(
            b"private text\n07 [SGM4:1] 2 3 4 5 6 7 8 END\n"
            b"08 [SGM4:1] 4 100 50 60 90 9 20 END\r\n[SGM4:1] 6 101"
        )
        state = read_scar(self.root)
        self.assertEqual((state["game_seconds"], state["food"], state["population_cap"]), (4, 100, 20))
        self.assertNotIn("private", str(state))

    def test_missing_and_invalid(self):
        with self.assertRaises(ValueError):
            read_scar(self.root)
        self.log.write_bytes(b"noise only")
        with self.assertRaises(ValueError):
            read_scar(self.log)

    def test_scar_contract(self):
        try:
            from lupa.lua51 import LuaRuntime
        except ImportError:
            self.skipTest("Install test dependencies to execute SCAR against a stub")
        lua = LuaRuntime()
        lua.execute("""
            RT_Food, RT_Wood, RT_Gold, RT_Stone, CT_Personnel=1,2,3,4,5
            humans=1
            function World_GetPlayerCount() return 2 end
            function World_GetPlayerAt(i) return i end
            function Player_IsHuman(p) return p<=humans end
            function World_GetGameTime() return 9.3 end
            function Player_GetResource(p,k) assert(p==1) return 25*k end
            function Player_GetCurrentPopulation(p,k) return 17 end
            function Player_GetMaxPopulation(p,k) return 30 end
            function Rule_AddInterval(f,s) assert(s==2) f() end
            function print(value) out=value end
        """)
        lua.execute((Path(__file__).resolve().parents[1] / "mods/aoe4/solo_economy.scar").read_text())
        lua.execute("SGM_Start()")
        self.log.write_text(lua.globals().out, encoding="utf-16-le")
        state = read_scar(self.log)
        self.assertEqual((state["stone"], state["gold"], state["population"]), (100, 75, 17))
        lua.execute("humans=2 out=nil SGM_Tick()")
        self.assertIsNone(lua.globals().out)
