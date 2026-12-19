"""Load tool specifications from a ubisunt TOML config file."""

import tomllib
from dataclasses import dataclass
from pathlib import Path

DEFAULT_CONFIG_PATH = Path.home() / ".config" / "ubisunt" / "config.toml"


@dataclass
class ToolSpec:
    name: str
    command: str
    version_args: list[str]


def read_config(path: Path = DEFAULT_CONFIG_PATH) -> list[ToolSpec]:
    """Read tool specifications from a TOML config file."""
    with path.open("rb") as f:
        data = tomllib.load(f)

    tools = data.get("tools")
    if not tools:
        raise ValueError(f"No [[tools]] entries found in {path}")

    tool_list: list[ToolSpec] = []
    for tool_dict in tools:
        name = tool_dict.get("name")
        if not name:
            raise ValueError(f"A [[tools]] entry in {path} is missing 'name'")

        tool = ToolSpec(
            name=name,
            command=tool_dict.get("command", name),
            version_args=tool_dict.get("version_args", ["--version"]),
        )
        tool_list.append(tool)
    return tool_list
