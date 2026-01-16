# MCP Interactive Chat (LangGraph + OpenAI)

A minimal interactive CLI chat application demonstrating how to use **MCP (Model Context Protocol)** with an LLM, using **LangChain / LangGraph-compatible agents** and **built-in conversation memory**.

This project is intended as a **reference implementation** for building MCP-powered agents that can connect to external tools (e.g. Airbnb MCP server) while maintaining conversational context.

---

## What This Project Does

- Creates an **MCP client** from a JSON config (`browser_mcp.json`)
- Spins up an **MCPAgent** with:
  - Built-in conversation memory
  - Tool / connector support via MCP servers
- Uses **OpenAI’s `gpt-4.1-mini`** for reliable tool-calling and reasoning
- Runs an **interactive terminal chat loop**
- Automatically manages MCP sessions and cleanup

---

## Tech Stack

- **Python 3.11+**
- **uv** (dependency & runtime manager)
- **LangChain / LangGraph**
- **OpenAI (ChatOpenAI)**
- **MCP (Model Context Protocol)**

---

## Project Structure

```text
.
├── app.py                # Interactive MCP chat application
├── browser_mcp.json      # MCP server configuration (e.g. Airbnb)
├── .env                  # Environment variables (API keys)
└── README.md
