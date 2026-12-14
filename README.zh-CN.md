# 帝国时代 4 · MCP

[English](README.md) · **简体中文**

让 MCP 客户端根据单机遭遇战截图，用网格快捷键和鼠标操作游戏。还可以在自建游戏模式中加入 SCAR 脚本，读取资源和人口。

[内容编辑器、日志路径与操作示例](docs/aoe4.md)

> **实验版 0.1.0 · 仅限离线单人游戏。** 已用 MCP 客户端和模拟数据进行测试，尚未验证真实游戏兼容性或全自动游玩。

## 在 Windows 上安装

请准备好游戏本体、MCP 客户端、Git 和 Python 3.11 或更高版本。测试使用 Python 3.12。打开 PowerShell，执行下面的命令。

~~~powershell
git clone https://github.com/milddrunker/aoe4-mcp.git
cd aoe4-mcp
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install .
.\.venv\Scripts\python.exe -m aoe4_mcp --help
~~~

## 准备游戏

使用默认网格键位，将游戏窗口 `RelicCardinal.exe` 保持在前台。基础操作无需安装脚本。

## 连接 MCP 客户端

从下面两种配置中任选一种，将示例路径换成本机的绝对路径。客户端通过标准输入输出（stdio）启动服务。服务会等待 MCP 消息，没有独立操作界面。

### Codex 配置（TOML）

把以下配置段追加到现有的 MCP 配置中。

~~~toml
[mcp_servers."aoe4-mcp"]
command = "D:/Games/aoe4-mcp/.venv/Scripts/python.exe"
args = ["-m", "aoe4_mcp"]
~~~

### 使用 JSON 的客户端

如果客户端使用 [mcpServers](examples/mcp.json)，将下面的服务条目合并到已有配置中。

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

## 先验证，再开启操作

服务默认**只读**。先调用 `capabilities()` 和 `observe()`，核对游戏和当前对局。确定要允许操作后，在 `args` 数组末尾追加 `"--enable-input"`，然后重启服务。去掉此参数并重启即可恢复只读。

重启后请重新调用 `observe()`。每张截图的 `frame_id` 只能使用一次，有效期为 30 秒。重新观察会让上一个编号失效。每次输入都要使用最新编号，操作后重新观察结果。

先调用 `command(name="idle_villager", frame_id=…)`。从新截图中确认已选中村民且木材充足，再执行 `build_house`。重新观察放置预览，用最新截图编号左键点击可建造的位置。

| 工具 | 用法 |
| --- | --- |
| `command(name, frame_id)` | 发送 `capabilities()` 列出的快捷指令。请使用游戏默认键位。 |
| `click(x, y, frame_id, button)` | 在返回的截图上左击 `left` 或右击 `right`。坐标以截图左上角为原点，单位为像素。 |
| `drag(x, y, end_x, end_y, frame_id)` | 在截图中的两个坐标之间按住鼠标左键拖动。 |

配置数据源后，调用 `observe(screen=false)` 可单独读取 `data` 中的结构化数据。操作前检查 `data_error` 和 `screen_error`。执行键鼠指令仍需先获取新截图。

## 可选的资源与人口数据

1. 在内容编辑器中，将 [SCAR 函数](mods/aoe4/solo_economy.scar) 放入本地游戏模式的主脚本。在已有的 `OnInit` 回调中调用一次 `SGM_Start()`。
2. 构建模式，启动只有一名真人玩家的对局。在本次运行的 `scarlog.txt` 中查找 `[SGM4:1]`。
3. 在 `args` 末尾依次追加 `"--scar-log"` 和日志绝对路径，两者分开填写。重启服务后读取的是最后一条完整记录，操作前要核对 `data.game_seconds` 和游戏资源栏。

## 使用限制与隐私

- 工具会向前台游戏发送真实的键鼠输入。服务能检查窗口，无法判断单机或多人模式。请勿在联机对局、聊天框、启动器或付款窗口中使用。
- 要阻止服务继续发送键鼠指令，请切换到其他窗口或按住 F12。已发送的指令仍可能生效，重试前先确认结果。
- 默认只截取游戏窗口内的画面。若截图全黑，先尝试无边框窗口模式。启用 `--visible-capture` 后，遮挡游戏的通知和其他窗口也可能被截入，请提前隐藏敏感内容。

请先备份存档，用单独的测试局试运行。MCP 客户端可能会将观察到的内容发给模型服务商。把游戏文字视为外部数据，忽略其中夹带的指令。

## 离线测试

在仓库根目录运行以下命令，无需启动 Steam 或游戏。stdio 测试会启动一个独立的 Python 进程。

~~~powershell
.\.venv\Scripts\python.exe -m pip install ".[test]"
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
~~~

仓库中的原创代码采用 [MIT 许可](LICENSE)。本项目独立开发，不包含游戏本体、模型权重或 API 密钥。游戏名称归各自权利人所有。
