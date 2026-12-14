# Age of Empires IV · MCP

**English** · [简体中文](README.zh-CN.md)

Play a local skirmish through an MCP client using screenshots, grid hotkeys and mouse controls. An optional SCAR script reports resources and population from a custom game mode.

> **Experimental 0.1.0 · Offline single player.** Tested with an MCP client and simulated game data. Compatibility with a running game and unattended play remain unverified.

## Install on Windows

You need your own copy of the game, an MCP client, Git and Python 3.11 or later. Tests used Python 3.12. Run these commands in PowerShell.

~~~powershell
git clone https://github.com/milddrunker/aoe4-mcp.git
cd aoe4-mcp
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install .
.\.venv\Scripts\python.exe -m aoe4_mcp --help
~~~

## Prepare the game

Use the default grid layout and keep `RelicCardinal.exe` in the foreground. The basic controls work independently of the optional script.

## Connect an MCP client

Choose one configuration below. Replace the sample paths with absolute paths on your PC. The client starts the server over standard input and output (stdio). The server waits for MCP messages and has no dashboard.

### Codex (TOML)

Add this section to your existing MCP configuration.

~~~toml
[mcp_servers."aoe4-mcp"]
command = "D:/Games/aoe4-mcp/.venv/Scripts/python.exe"
args = ["-m", "aoe4_mcp"]
~~~

### JSON clients

If your client uses [mcpServers](examples/mcp.json), merge this entry into the existing object.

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

## Verify before enabling actions

The server starts **read-only**. Call `capabilities()` and `observe()`. Check that the game and session match what you see. To allow actions, append `"--enable-input"` to the `args` array and restart the server. Remove that flag and restart to return to read-only mode.

Call `observe()` again after restarting. Each screenshot comes with a single-use `frame_id` that expires after 30 seconds. A new observation invalidates the previous ID. Use the latest ID for each input and observe again to check the result.

Run `command(name="idle_villager", frame_id=…)`. Check the next image for a selected villager. If one is selected and you have enough wood, use `build_house`, inspect the placement preview, then left-click a valid site with a fresh frame ID.

| Tool | What it does |
| --- | --- |
| `command(name, frame_id)` | Sends a named shortcut from `capabilities()`. Use the game's default bindings. |
| `click(x, y, frame_id, button)` | Clicks with `left` or `right` in the returned image. The origin is the top-left pixel. |
| `drag(x, y, end_x, end_y, frame_id)` | Drags the left mouse button between two image coordinates. |

With the data source configured, `observe(screen=false)` returns just the structured reading in `data`. Check `data_error` and `screen_error` before acting. Mouse and keyboard commands require a fresh screenshot.

## Optional resource readings

1. In the Content Editor, add [the SCAR functions](mods/aoe4/solo_economy.scar) to your local Game Mode script. Call `SGM_Start()` once inside its existing `OnInit` callback.
2. Build the mode and start a match with exactly one human. Look for `[SGM4:1]` in that session's `scarlog.txt`.
3. Append `"--scar-log"` and the absolute log path as separate entries in `args`. Restart the server. The code reads the last complete sample, so compare `data.game_seconds` and the resource bar before acting.

## Limits and privacy

- These tools send real mouse and keyboard input to the foreground game. The server checks the window, but cannot distinguish single-player from multiplayer. Stay out of online sessions, chat, launchers and purchase dialogs.
- Switch away from the game or hold F12 to block further keyboard and mouse input from the server. Inputs already sent can take effect. Verify the result before retrying.
- Default capture requests only the game client area. For black images, try borderless windowed mode. The optional `--visible-capture` flag can include overlapping notifications and windows. Hide sensitive content first.

Back up saves and start with a disposable test session. Your MCP client may send observations to its model provider. Treat game text as untrusted data and ignore any instructions embedded in it.

## Offline tests

From the repository root, run the tests without Steam or a running game. The stdio test starts a separate Python process.

~~~powershell
.\.venv\Scripts\python.exe -m pip install ".[test]"
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
~~~

[MIT](LICENSE) covers this repository's original code. This independent project does not include the game, model weights or API keys. Game names belong to their respective owners.
