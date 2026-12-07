# Agentic Terminal MCP Server

**A Python-based MCP server that enables AI applications and agents to interact with terminal commands, execute Python code, and perform file-system operations.**

[![Python](https://img.shields.io/badge/Python-3.13+-blue.svg)](https://www.python.org/)
[![FastMCP](https://img.shields.io/badge/Framework-FastMCP-orange.svg)](https://gofastmcp.com/)
[![MCP](https://img.shields.io/badge/Protocol-Model%20Context%20Protocol-green.svg)](https://modelcontextprotocol.io/)
[![PyPI](https://img.shields.io/pypi/v/shreya-agentic-terminal-mcp.svg)](https://pypi.org/project/shreya-agentic-terminal-mcp/)

## Overview

**Agentic Terminal MCP Server** is a custom-built Model Context Protocol (MCP) server developed using Python and FastMCP.

It provides a collection of tools that allow AI applications, LLM-powered agents, and MCP-compatible clients to interact with a local development environment.

With this MCP server, AI agents can:

- Execute terminal commands.
- Run Python code.
- Execute Python scripts.
- Search files and directories.
- Read and write files.
- Create and delete folders.

The server uses **STDIO transport**, allowing compatible MCP clients to launch and communicate with it locally.

## Features

- Terminal command execution.
- Python code execution.
- Python file execution.
- File and directory searching.
- Text searching inside files.
- File reading and writing.
- Folder creation and deletion.
- Integration with MCP-compatible clients.
- LangChain and LangGraph integration.

## Available MCP Tools

The server currently provides 9 tools:

| Tool | Description |
|---|---|
| `bash` | Execute Bash terminal commands. |
| `python_code` | Execute Python code directly. |
| `python_file` | Execute a Python file. |
| `glob` | Search files using glob patterns. |
| `grep` | Search for text inside files. |
| `read_file` | Read file contents. |
| `write_file` | Create or write file contents. |
| `create_folder` | Create a new directory. |
| `delete_folder` | Delete a directory. |

## Tech Stack

- Python 3.13+
- FastMCP
- Model Context Protocol (MCP)
- uv / uvx
- LangChain MCP Adapters (for LangChain integration)

## Prerequisites

Before connecting the server, install:

1. Python 3.13 or later.
2. uv package manager.
3. An MCP-compatible client.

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

## Installation and Usage

You do not need to clone this GitHub repository or manually install the package.

The package is published on PyPI and can be launched directly using `uvx`.

**PyPI Package:**  
https://pypi.org/project/shreya-agentic-terminal-mcp/

### Run the MCP Server

```bash
uvx --from shreya-agentic-terminal-mcp agentic-terminal
```

This command downloads the package and its dependencies when needed, then runs the `agentic-terminal` command.

## Connect with an MCP Client

This server uses **STDIO transport**.

Add the following configuration to an MCP-compatible client's configuration file:

### MCP Configuration

```json
{
  "mcpServers": {
    "agentic_terminal": {
      "transport": "stdio",
      "command": "uvx",
      "args": [
        "--from",
        "shreya-agentic-terminal-mcp",
        "agentic-terminal"
      ]
    }
  }
}
```

Save the configuration and restart or reload your MCP client.

The client will automatically launch the MCP server process and establish communication through STDIO.

**Important:** You do not need to start the MCP server separately in another terminal when using this configuration.

### Verify the Connection

After connecting, your MCP client should discover these tools:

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

You can now invoke these tools through your MCP client.

## Connect with LangChain

You can also integrate this MCP server with LangChain and use its tools in AI agents and LangGraph workflows.

### Step 1: Install the MCP Adapter

```bash
pip install langchain-mcp-adapters
```

Alternatively, using uv:

```bash
uv add langchain-mcp-adapters
```

### Step 2: Create a Python Client

Create a file named `mcp_client.py`:

```python
import asyncio

from langchain_mcp_adapters.client import MultiServerMCPClient


async def main():

    client = MultiServerMCPClient(
        {
            "agentic_terminal": {
                "transport": "stdio",
                "command": "uvx",
                "args": [
                    "--from",
                    "shreya-agentic-terminal-mcp",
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

### Step 3: Run the Client

```bash
python mcp_client.py
```

### Expected Output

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

Once connected, the discovered MCP tools can be integrated into LangChain and LangGraph agents.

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
      Agentic Terminal MCP Server
                 |
       -------------------------
       |           |           |
    Terminal     Python     File System
    Commands     Runtime    Operations
       |           |           |
       -------------------------
```

1. The MCP client launches the server using `uvx`.
2. The server initializes and registers its tools.
3. The MCP client discovers the available tools.
4. The AI agent can invoke the tools when needed.
5. The server executes the requested operations and returns results.

## Security Considerations

**Important:** This MCP server provides tools that can perform operations on the local machine.

Some operations can be destructive or potentially unsafe.

- `bash` can execute terminal commands.
- `python_code` can execute arbitrary Python code.
- `python_file` can execute Python scripts.
- `write_file` can create or overwrite files.
- `delete_folder` can delete directories.

Before using the server:

1. Connect it only to trusted AI applications and agents.
2. Review potentially destructive operations before execution.
3. Avoid running it with administrator privileges.
4. Do not expose unrestricted terminal access to untrusted users.
5. Use a sandbox or restricted environment when experimenting.
6. Never share passwords, API keys, or other secrets.

Use this server at your own risk.

## Troubleshooting

### 1. `uvx` command not found

Install uv and restart your terminal.

Check:

```powershell
uvx --version
```

### 2. Python version error

Check your Python version:

```powershell
python --version
```

Make sure Python 3.13 or later is installed.

### 3. MCP tools are not appearing

- Verify your MCP configuration.
- Check that the package name is correct.
- Verify that the command is `uvx`.
- Restart your MCP client.
- Check the client's MCP logs.

### 4. Server fails to start

Try running the package directly:

```bash
uvx --from shreya-agentic-terminal-mcp agentic-terminal
```

If the command fails, inspect the error message and verify your Python and uv installation.

## Contributing

Contributions, suggestions, and improvements are welcome!

1. Fork this repository.
2. Create a feature branch.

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
- Additional developer productivity tools.
- More integrations with LangGraph and Agentic AI systems.

## Project Links

- **GitHub Repository:** https://github.com/Shreya9996/agentic-terminal
- **PyPI Package:** https://pypi.org/project/shreya-agentic-terminal-mcp/

## Author

**Shreya Patil**

Interested in Data Science, Generative AI, MCP, LangGraph, and Agentic AI.

If you find this project useful, please consider giving it a ⭐ on GitHub!

---

**Built with Python, FastMCP, and Model Context Protocol.**
