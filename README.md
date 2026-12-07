# Agentic Terminal MCP Server

**A custom MCP (Model Context Protocol) server that gives AI applications access to terminal commands, Python execution, file operations, and project management tools.**

[![Python](https://img.shields.io/badge/Python-3.13+-blue.svg)](https://www.python.org/)
[![MCP](https://img.shields.io/badge/Protocol-MCP-green.svg)](https://modelcontextprotocol.io/)
[![FastMCP](https://img.shields.io/badge/Powered%20by-FastMCP-orange.svg)](https://gofastmcp.com/)

## Overview

Agentic Terminal MCP Server is a custom-built MCP server that allows AI applications and agents to interact with a local development environment through a collection of tools.

It follows the Model Context Protocol (MCP), enabling compatible clients to discover and invoke tools exposed by the server.

Instead of manually performing every terminal or file operation, an AI agent can use the available MCP tools to interact with the filesystem and execute supported operations.

## Features

- Execute terminal commands.
- Execute Python code.
- Run Python scripts.
- Search files using glob patterns.
- Search file contents using grep.
- Read files.
- Write and modify files.
- Create directories.
- Delete directories.

## Available MCP Tools

The server currently exposes **9 tools**:

| Tool | Description |
|---|---|
| `bash` | Execute Bash terminal commands. |
| `python_code` | Execute Python code directly. |
| `python_file` | Execute a Python file. |
| `glob` | Search files using glob patterns. |
| `grep` | Search for text inside files. |
| `read_file` | Read the contents of a file. |
| `write_file` | Create or write file contents. |
| `create_folder` | Create a new directory. |
| `delete_folder` | Delete a directory. |

## Tech Stack

- Python 3.13+
- FastMCP
- Model Context Protocol (MCP)
- uv – Python package and project manager

## Prerequisites

Before installing the server, make sure you have:

1. Python 3.13 or later.
2. Git installed.
3. uv installed.
4. An MCP-compatible client.

### Install uv

**Windows (PowerShell):**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**macOS / Linux:**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Official documentation: https://docs.astral.sh/uv/

## Installation

### Step 1: Clone the repository

Replace the repository URL with the actual GitHub repository URL.

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

### Step 2: Navigate to the project

```bash
cd YOUR_REPOSITORY
```

### Step 3: Install dependencies

```bash
uv sync
```

This command creates the virtual environment and installs the dependencies specified in `pyproject.toml`.

### Step 4: Run the MCP server

```bash
uv run agentic-terminal
```

The server starts using the configured project entry point.

**Note:** When using STDIO transport, the MCP client normally starts and manages the server process. You do not need to start a separate server terminal when the client is configured to launch it.

## Project Structure

```text
YOUR_REPOSITORY/
│
├── Src/
│   └── agentic_terminal/
│       ├── __init__.py
│       └── main.py
│
├── pyproject.toml
├── uv.lock
├── README.md
└── .gitignore
```

## Connect with an MCP Client

This project uses **STDIO transport** for local MCP communication.

### 1. Configure your MCP client

The following is a generic MCP configuration example for a client that supports the `mcpServers` configuration format.

```json
{
  "mcpServers": {
    "agentic-terminal": {
      "command": "uv",
      "args": [
        "--directory",
        "ABSOLUTE_PATH_TO_YOUR_REPOSITORY",
        "run",
        "agentic-terminal"
      ]
    }
  }
}
```

Replace `ABSOLUTE_PATH_TO_YOUR_REPOSITORY` with the actual absolute path of the cloned repository.

**Windows example:**

```json
{
  "mcpServers": {
    "agentic-terminal": {
      "command": "uv",
      "args": [
        "--directory",
        "C:\\Users\\YourName\\Projects\\YOUR_REPOSITORY",
        "run",
        "agentic-terminal"
      ]
    }
  }
}
```

Save this configuration in the MCP configuration file used by your client. The exact configuration location depends on the application.

Restart or reload the MCP client after saving the configuration.

### 2. Verify the connection

After connecting, your MCP client should discover the available tools:

```text
bash
python_code
python_file
glob
grep
read_file
write_file
create_folder
delete_folder
```

You can now invoke these tools through your connected MCP client.

## Connect with LangChain

You can also connect this MCP server with LangChain using `langchain-mcp-adapters`.

### Install the adapter

```bash
uv add langchain-mcp-adapters
```

### Example client

```python
import asyncio

from langchain_mcp_adapters.client import MultiServerMCPClient


async def main():

    client = MultiServerMCPClient(
        {
            "agentic_terminal": {
                "transport": "stdio",
                "command": "uv",
                "args": [
                    "--directory",
                    "ABSOLUTE_PATH_TO_YOUR_REPOSITORY",
                    "run",
                    "agentic-terminal"
                ]
            }
        }
    )

    tools = await client.get_tools()

    print("Available MCP Tools:")

    for tool in tools:
        print(tool.name)


if __name__ == "__main__":
    asyncio.run(main())
```

Replace the repository path with the path on your computer.

### Expected output

```text
Available MCP Tools:

bash
python_code
python_file
glob
grep
read_file
write_file
create_folder
delete_folder
```

You can then pass the discovered tools to a LangChain or LangGraph agent.

## How It Works

```text
       AI Application / Agent
                 |
                 |
            MCP Client
                 |
                 |
          STDIO Transport
                 |
                 |
       Agentic Terminal MCP
                 |
       ---------------------
       |         |         |
    Terminal   Python   File System
    Commands   Runtime   Operations
       |         |         |
       ---------------------
```

The MCP client communicates with the server using STDIO. The server exposes its tools, and the client can invoke them when required.

## Security Considerations

**Important: This server provides tools that can perform operations on your local machine.**

Some tools have potentially destructive capabilities.

- The `bash` tool can execute terminal commands.
- The `python_code` tool can execute Python code.
- The `python_file` tool can run Python scripts.
- The `write_file` tool can modify or overwrite files.
- The `delete_folder` tool can delete directories.

Before using this server:

1. Only connect it to AI clients and agents you trust.
2. Review commands before allowing execution.
3. Avoid running the server with administrator privileges.
4. Do not expose unrestricted terminal access to untrusted users.
5. Use a sandbox or restricted environment for experimentation.
6. Never store API keys, passwords, or other secrets in the repository.

**Use at your own risk.** The developer is not responsible for damage caused by unsafe commands or file operations.

## Troubleshooting

### 1. `uv` command not found

Install uv and restart your terminal.

### 2. Python version error

Make sure Python 3.13 or later is installed.

```bash
python --version
```

### 3. MCP tools are not appearing

- Verify the repository path in your client configuration.
- Run `uv sync` inside the project directory.
- Check that the `agentic-terminal` entry point is configured correctly.
- Restart your MCP client.
- Check the client's MCP logs for startup errors.

### 4. Server connection fails

Verify that the command works from your terminal:

```bash
uv run agentic-terminal
```

Also make sure the configured command and project path are correct.

## Contributing

Contributions are welcome!

1. Fork this repository.
2. Create a new branch.

```bash
git checkout -b feature/your-feature
```

3. Make your changes.
4. Commit your changes.

```bash
git commit -m "Add: your feature"
```

5. Push your branch.

```bash
git push origin feature/your-feature
```

6. Open a Pull Request.

## Future Improvements

- Docker-based deployment.
- Remote MCP connectivity.
- Improved command execution security.
- More file management tools.
- Integration with LangGraph agents.
- Additional developer productivity tools.

## Author

**Shreya Patil**

Building AI-powered applications, MCP servers, and Agentic AI systems.

---

If you find this project useful, consider giving the repository a ⭐ on GitHub!

**Built with Python, FastMCP, and Model Context Protocol.**
