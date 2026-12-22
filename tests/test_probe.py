from pathlib import Path

import pytest

from ubisunt.config import ToolSpec
from ubisunt.probe import resolve_path


def test_resolve_path_found(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    fake_cmd = tmp_path / "git"
    fake_cmd.touch()
    fake_cmd.chmod(0o755)
    monkeypatch.setenv("PATH", str(tmp_path))

    tool = ToolSpec(name="git", command="git", version_args=["--version"])

    assert resolve_path(tool) == fake_cmd


def test_resolve_path_missing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PATH", str(tmp_path))

    tool = ToolSpec(name="git", command="git", version_args=["--version"])

    assert resolve_path(tool) is None


def test_resolve_path_uses_command_not_name(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    fake_cmd = tmp_path / "rg"
    fake_cmd.touch()
    fake_cmd.chmod(0o755)
    monkeypatch.setenv("PATH", str(tmp_path))

    tool = ToolSpec(name="ripgrep", command="rg", version_args=["--version"])

    assert resolve_path(tool) == fake_cmd


def test_resolve_path_ignores_non_executable(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    fake_cmd = tmp_path / "rg"
    fake_cmd.touch()
    monkeypatch.setenv("PATH", str(tmp_path))

    tool = ToolSpec(name="ripgrep", command="rg", version_args=["--version"])

    assert resolve_path(tool) is None
