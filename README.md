# Template Project

A modular Python project template with support for engine logic, CLI, MCP (Model Context Protocol), and REST API implementations.

## Project Structure

```
template/
├── src/template/
│   ├── engine/          # Core business logic and data processing
│   ├── cli/             # Command-line interface entry points
│   ├── mcp/             # Model Context Protocol server implementations
│   └── rest_api/        # FastAPI-based RESTful API endpoints
├── tests/               # Pytest test suite
├── pyproject.toml       # Project metadata, dependencies, and tool configuration
└── .venv/               # Virtual environment (managed by uv)
```

## Module Rationale

### engine/
Contains pure business logic and data processing classes. These modules have no external dependencies on web frameworks or protocol implementations, making them easy to test and reuse across different interfaces (CLI, API, MCP). The `Calculator` and `DataProcessor` classes demonstrate this separation.

### cli/
Provides command-line entry points for running the application from terminal. This module depends on engine but remains independent of web frameworks, allowing the same core logic to be exposed via CLI without additional abstraction layers.

### mcp/
Implements Model Context Protocol servers for AI agent integration. MCP enables external tools and data sources to be exposed to LLM-powered applications through a standardized interface. The `MCPServer` class provides a framework for registering and handling tool requests.

### rest_api/
Exposes functionality via REST endpoints using FastAPI. This module demonstrates how to create JSON APIs with automatic OpenAPI documentation, request validation via Pydantic models, and standard CRUD operations.

### tests/
Contains pytest test cases organized by module. Tests are configured to run from the project root and cover both success paths and error conditions (e.g., division by zero, empty list operations).

## Dependencies

- **Core**: Python 3.10+
- **Dev**: pytest for testing
- **REST API**: FastAPI, uvicorn (optional)
- **MCP**: mcp package (optional)

Dependencies are managed via uv and declared in `pyproject.toml` under `[dependency-groups]`.
