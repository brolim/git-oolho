# Git Oolho

Git Oolho is a tool that helps you visualize and commit your Git repositories in a clean way. It is powered by Python and PyQt.

## Features

- Visualize your diffs in a clear and concise manner
- Commit your changes with ease; amend is a part of the process
- Support for multiple repositories
- Easy to use interface all with keyboard shortcuts

## Installation

### Binary (Linux)

Download the `git-oolho` binary from the [releases page](https://github.com/brolim/git-oolho/releases) and place it somewhere on your `$PATH`:

```bash
chmod +x git-oolho
mv git-oolho ~/.local/bin/
```

Git automatically discovers subcommands named `git-<name>` on your PATH, so you can now run:

```bash
git oolho
```

### From source

Requires [uv](https://docs.astral.sh/uv/) and Python 3.12+.

```bash
git clone https://github.com/brolim/git-oolho.git
cd git-oolho
uv sync
```

Then run with:

```bash
uv run git-oolho
```

## Usage

Navigate to any git repository and run:

```bash
git oolho
```

This opens a PyQt window showing your current diffs, letting you review and commit changes with keyboard shortcuts.

## Development

Set up the development environment:

```bash
uv sync
git config core.hooksPath .githooks
```

Run the app during development:

```bash
uv run git-oolho
```

### Building the binary

To produce a standalone Linux binary with PyInstaller:

```bash
uv run pyinstaller --onefile --name git-oolho src/git_oolho/main.py
```

The binary will be in `dist/git-oolho`.
