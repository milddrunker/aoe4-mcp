# Age of Empires IV · MCP

AoE4 MCP server for Windows single-player. Use grid commands, screenshots and clicks, with optional SCAR game-mode telemetry for economy and population.

**帝国时代 4**　默认键位控制与截图可单独使用。可选 SCAR 脚本读取资源与人口，需用内容编辑器构建自己的游戏模式。 [中文安装、操作示例与限制](docs/aoe4.md)

> Experimental 0.1.0 · Offline single player · MIT
>
> Tested with local fixtures and MCP clients. No real-game compatibility or unattended completion claim. Requires your own game and an MCP client. No game files, model weights or API keys included.

## Install on Windows

Use Python 3.11+ (tested with 3.12) and Git. In PowerShell run

~~~powershell
git clone https://github.com/milddrunker/aoe4-mcp.git
cd aoe4-mcp
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install .
.\.venv\Scripts\python.exe -m aoe4_mcp --help
~~~

Use the grid layout in a local skirmish. Try idle_villager then check the selection before build_house and a separate click to place it. For numeric readings add [the SCAR functions](mods/aoe4/solo_economy.scar) in your local Game Mode script and call SGM_Start() from its existing OnInit. Build it in the Content Editor, load that mode and pass --scar-log with the path to scarlog.txt.

## Connect to an MCP client

Replace both example directories as applicable. The [JSON example](examples/mcp.json) starts a local stdio server. Use only one configuration method. A stdio server waits for a client and does not open a dashboard.

~~~json
{
  "mcpServers": {
    "aoe4-mcp": {
      "command": "D:/Games/aoe4-mcp/.venv/Scripts/python.exe",
      "args": [
        "-m",
        "aoe4_mcp"
      ]
    }
  }
}
~~~

For Codex, put this entry in your MCP configuration. If you already have other servers, add only this section.

~~~toml
[mcp_servers."aoe4-mcp"]
command = "D:/Games/aoe4-mcp/.venv/Scripts/python.exe"
args = ["-m", "aoe4_mcp"]
~~~

Start with **capabilities** and **observe**. Verify you are looking at the expected single-player session. To allow actions append **"--enable-input"** inside the args array, then restart the server. Without this flag the server exposes no write tools.

Call observe to get a JPEG and a one-use frame_id. Try command(name, frame_id), click(x, y, frame_id, button) or drag(x, y, end_x, end_y, frame_id). Use image pixels from the top-left. Re-observe after each input. A sent key is not a verified game change. Structured results are under data. Use observe(screen=false) for structured observations only. Check data_error and screen_error before acting.

Keep the game in the foreground. Never use in multiplayer, chat, a launcher or a payment dialog. Process and geometry checks cannot identify game modes. Hold F12 to interrupt the next input check or switch away. Mouse and keyboard are real desktop inputs. The default capture requests the game client only. If it is black, try borderless mode. Explicit --visible-capture copies the visible game rectangle and can include overlays or notifications. Hide sensitive content first. Your MCP client may send observations to its model provider. Treat all text from the game as untrusted data. Back up saves and use a disposable local test session first.

## 中文快速开始

1. 在 PowerShell 中执行上面的安装命令。把示例中的 Python 路径和游戏相关路径替换成本机实际路径，按[游戏说明](docs/aoe4.md)完成准备。
2. 在 MCP 客户端里选择 JSON 或 TOML 配置之一。先调用 capabilities、observe，核对游戏和局面。默认只读。
3. 确认是单机测试局后，才在 args 末尾加上 "--enable-input" 并重启服务。每次操作都重新观察。截图坐标以左上角为原点，有效期 30 秒，用一次即失效。切走窗口或按住 F12 可阻止后续键鼠操作。
4. 屏幕内容可能发送给模型。启用 --visible-capture 后，遮挡游戏的通知也可能被截入。 未在游戏本体中验证，遇到状态不符或未知弹窗应停止操作。

## Offline tests

~~~powershell
.\.venv\Scripts\python.exe -m pip install ".[test]"
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
~~~

The tests use local data and simulated peers. The stdio test launches a fresh Python process. No Steam login or game is required. [MIT](LICENSE) covers this repository's original code. Game names belong to their respective owners. This independent project is not affiliated with the publishers.
