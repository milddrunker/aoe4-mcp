from pathlib import Path

from .telemetry import read_scar

NAME = "aoe4-mcp"
DESCRIPTION = "Age of Empires IV. Grid hotkeys. Select a villager before build commands, then place with a separate left click. Optional SCAR log is sampled, not synchronous."
EXES = {"RelicCardinal.exe"}
COMMANDS = {
    "town_center": ("h",),
    "idle_villager": (".",),
    "queue_villager": ("q",),
    "center_camera": ("backspace",),
    "military_buildings": ("f1",),
    "economic_buildings": ("f2",),
    "technology_buildings": ("f3",),
    "cycle_selection": ("tab",),
    "back": ("esc",),
    "build_house": ("q", "q"),
    "build_barracks": ("q", "s"),
    "build_mill": ("q", "w"),
    "build_lumber_camp": ("q", "e"),
    "build_mining_camp": ("q", "r"),
    "build_farm": ("q", "a"),
    "build_market": ("w", "w"),
    "build_town_center": ("w", "e"),
    **{f"select_group_{i}": (str(i),) for i in range(1, 10)},
    **{f"assign_group_{i}": (f"ctrl+{i}",) for i in range(1, 10)},
}


def options(parser):
    parser.add_argument(
        "--scar-log",
        type=Path,
        help="Trusted scarlog.txt or Logfiles directory for the optional telemetry mod",
    )


def configure(args):
    return COMMANDS, (lambda: read_scar(args.scar_log)) if args.scar_log else None, None
