from pathlib import Path
from textwrap import dedent

import pytest

from ubisunt.config import ToolSpec, read_config


def test_read_config_default(tmp_path: Path) -> None:
    fake_file = tmp_path / "config.toml"
    fake_file.write_text('[[tools]]\nname = "git"\n')
    assert read_config(fake_file) == [
        ToolSpec(name="git", command="git", version_args=["--version"])
    ]


def test_read_config_override_command(tmp_path: Path) -> None:
    fake_file = tmp_path / "config.toml"
    fake_file.write_text('[[tools]]\nname = "ripgrep"\ncommand = "rg"\n')
    assert read_config(fake_file) == [
        ToolSpec(name="ripgrep", command="rg", version_args=["--version"])
    ]


def test_read_config_override_version(tmp_path: Path) -> None:
    fake_file = tmp_path / "config.toml"
    fake_file.write_text('[[tools]]\nname = "tmux"\nversion_args = ["-V"]\n')
    assert read_config(fake_file) == [
        ToolSpec(name="tmux", command="tmux", version_args=["-V"])
    ]


def test_read_config_list(tmp_path: Path) -> None:
    fake_file = tmp_path / "config.toml"
    fake_file.write_text(
        dedent("""\
            [[tools]]
            name = "git"

            [[tools]]
            name = "ripgrep"
            command = "rg"

            [[tools]]
            name = "tmux"
            version_args = ["-V"]
        """)
    )
    assert read_config(fake_file) == [
        ToolSpec(name="git", command="git", version_args=["--version"]),
        ToolSpec(name="ripgrep", command="rg", version_args=["--version"]),
        ToolSpec(name="tmux", command="tmux", version_args=["-V"]),
    ]


def test_read_config_missing_file(tmp_path: Path) -> None:
    missing_file = tmp_path / "does_not_exist.toml"
    with pytest.raises(FileNotFoundError):
        read_config(missing_file)


def test_read_config_empty_file(tmp_path: Path) -> None:
    fake_file = tmp_path / "config.toml"
    fake_file.write_text("")
    with pytest.raises(ValueError, match="tools"):
        read_config(fake_file)


def test_read_config_missing_name(tmp_path: Path) -> None:
    fake_file = tmp_path / "config.toml"
    fake_file.write_text('[[tools]]\ncommand = "rg"\n')
    with pytest.raises(ValueError, match="name"):
        read_config(fake_file)
