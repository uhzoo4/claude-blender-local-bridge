# Claude Blender Local Bridge

A lightweight and local Claude ↔ Blender pipeline built as a workaround after unstable addon / integration behavior.

## Why I Built This

The original workflow was unreliable on my machine and kept crashing.

Instead of waiting for fixes, I built a simpler local bridge:

Claude Desktop → MCP Server → Local HTTP Bridge → Blender

Goal:

- lightweight
- beginner understandable
- low overhead
- stable on low-end systems
- direct and local

## Why This Is Lightweight

This project avoids:

- heavy wrappers
- unnecessary dependencies
- cloud routing
- complex architecture

Uses:

- Python
- FastMCP
- local HTTP server
- Blender timer queue

Everything runs locally.

## Requirements

Install:

1. Python 3.10+

Check:

```cmd
python --version
```

2. UV

Install in CMD / PowerShell:

```cmd
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verify:

```cmd
uv --version
```

## Folder Structure

```
claude-blender-local-bridge/
│
├── blender_addon/
│   └── claude_bridge.py
│
├── mcp_server/
│   └── custom_mcp.py
│
├── claude_desktop_config.json
└── README.md
```

## Setup Tutorial

### Step 1
Install Python and UV.

### Step 2
Install Blender addon:

Edit → Preferences → Add-ons → Install → select `claude_bridge.py`

Enable addon.

### Step 3
Edit Claude Desktop config using the provided JSON.

Replace:

`PATH_TO_PROJECT_FOLDER`

with your actual folder path.

### Step 4
Restart Claude Desktop.

### Step 5
Test Blender connection.

## What I Learned

This started as a problem-solving exercise.

Things learned:

- local networking basics
- debugging broken tools
- Blender automation flow
- MCP concepts
- building a workaround instead of waiting

Small engineering experiments matter.
