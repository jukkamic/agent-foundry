# Agent Foundry

A monorepo containing agent-based projects, designed for development with VS Code Dev Containers.

## Projects

### Main Project: Agent Foundry & Claude Sandbox
The root workspace for building and experimenting with AI agents using Claude Code.

- **Python:** 3.13
- **Node.js:** LTS
- **Tools:** Claude Code CLI, common utilities

### Helsinki Snow Sentinel
A weather monitoring agent that checks Helsinki's weather and logs a "Vibe Check" when it detects snow.

- **Python:** 3.11
- **Location:** `helsinki-snow-sentinel/`
- **API:** Uses free wttr.in API (no API key required)

## Development with VS Code Dev Containers

This monorepo supports independent dev containers for each project. You can choose which project to work on based on your needs.

### Option 1: Main Project (Agent Foundry)

Open the root folder in a dev container:

1. Open VS Code
2. Open the `agent-foundry` folder
3. When prompted, click **Reopen in Container** (or run **Dev Containers: Reopen in Container** from Command Palette)

This starts the main development environment with:
- Python 3.13
- Node.js LTS
- Claude Code CLI installed globally
- Python virtual environment at `.venv/`

### Option 2: Helsinki Snow Sentinel

Open the sentinel project in its own isolated container:

1. Open VS Code
2. Open the `agent-foundry/helsinki-snow-sentinel` folder
3. When prompted, click **Reopen in Container** (or run **Dev Containers: Reopen in Container** from Command Palette)

This starts a lightweight container with:
- Python 3.11
- `requests` library pre-installed

## Running the Helsinki Snow Sentinel

Once inside the Helsinki Snow Sentinel container:

```bash
python sentinel.py
```

The script will:
1. Fetch current weather for Helsinki, Finland
2. Check if it's snowing
3. If snow is detected, append a "Vibe Check" entry to `vibe_check.md`

### Testing

The sentinel supports a mock mode for testing without network access:

```bash
.venv/bin/python sentinel.py --mock
```

This simulates snow conditions at -2°C, triggering the full vibe-check logging flow.

## Manual Dev Container Selection

If VS Code doesn't prompt you automatically, you can manually select a dev container:

1. Press `F1` or `Ctrl+Shift+P` to open Command Palette
2. Type **Dev Containers: Reopen in Container**
3. VS Code will detect the appropriate `devcontainer.json` based on the folder you opened

### Opening a Specific Subfolder

To work on Helsinki Snow Sentinel independently:

```bash
code /path/to/agent-foundry/helsinki-snow-sentinel
```

Then reopen in container when prompted.

## Requirements

- [Visual Studio Code](https://code.visualstudio.com/)
- [Dev Containers extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)
- [Docker](https://www.docker.com/) (running)

## Project Structure

```
agent-foundry/
├── .devcontainer/
│   └── devcontainer.json     # Main project container config
├── .venv/                    # Python virtual environment (main)
├── helsinki-snow-sentinel/
│   ├── .devcontainer.json    # Sentinel container config
│   ├── sentinel.py           # Main weather script
│   ├── vibe_check.md         # Generated snow log
│   └── CLAUDE.md             # Project documentation
└── README.md
```
