# ubisunt

> *Ubi sunt* (Latin: "where are they?" — *ubi* "where?" + *sunt* "they are")

A small CLI that answers three questions about the developer tools on your machine: **what is installed, which version, and where does it live?**

Built for macOS and Linux (v1 tested on macOS).

> **Status: early development.** The example output and commands below describe the v1 target. See the [roadmap](#roadmap) for what actually works today.

## Why

My tools come from several places: Homebrew, `uv tool install`, and the system package manager. No single command shows all of them together, so I kept a hand-written list in a notebook. The list went stale and collected typos.

Without a clear view of the tools I rely on, it feels like building on a house of cards. Having one orderly place to check what is on my machine—and clean up what I forgot I installed—lets me dance with entropy rather than trying to order chaos.

`ubisunt` replaces the notebook: one command, always current, same output on every machine.

## Example

See your configured tools at a glance:

```console
$ ubisunt
TOOL      VERSION   SOURCE     PATH
git       2.56.0    homebrew   /opt/homebrew/bin/git
ripgrep   15.2.0    homebrew   /opt/homebrew/bin/rg
uv        0.13.9    homebrew   /opt/homebrew/bin/uv
ruff      0.17.6    uv         ~/.local/bin/ruff
```

Generate a Markdown version to paste into notes or a dotfiles repo:

```console
$ ubisunt --markdown > installed.md
```

## Install

Requires Python 3.14+ and [uv](https://docs.astral.sh/uv/).

```console
uv tool install git+https://github.com/alvaradojr/ubisunt
```

## Configuration

`ubisunt` reads the list of tools to check from `~/.config/ubisunt/config.toml`:

```toml
[[tools]]
name = "git"

[[tools]]
name = "ripgrep"
command = "rg"            # executable name, if different from the tool name

[[tools]]
name = "tmux"
version_args = ["-V"]     # for tools that do not use --version
```

A starter config is in [`config.example.toml`](config.example.toml).

## How it works

For each tool in the config, `ubisunt`:

1. Finds the executable on your `PATH`.
2. Runs its version command and extracts the version number from the output.
3. Works out the source (Homebrew, uv, system) from the install path.

`ubisunt` is fast, offline, and read-only. It never installs, updates, or removes anything.

## Roadmap

**v1**

- [X] Read the tool list from a TOML config
- [ ] Resolve the path of each tool
- [ ] Detect and parse the version
- [ ] Detect the source from the path
- [ ] Table output
- [ ] `--markdown` output
- [ ] Tested on macOS

**Later**

- [ ] Tested on Fedora
- [ ] `--json` output
- [ ] Diff two saved JSON snapshots (`ubisunt diff`)
- [ ] Generate a starter config from common tools on `PATH` (`ubisunt init`)

## Development

```console
git clone https://github.com/alvaradojr/ubisunt
cd ubisunt
uv sync
uv run pytest
uv run ruff check
uv run mypy src
```

## License

MIT. See [LICENSE](LICENSE).
