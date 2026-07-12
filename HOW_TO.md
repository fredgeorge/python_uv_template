# How to Setup and Use Template Project

## Initial Setup

### Prerequisites

- **uv** (Python package manager): Install via Homebrew or official installer
  ```bash
  # macOS/Linux
  brew install uv
  
  # Or via official installer
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

- **Python 3.10+**: Automatically managed by uv (no manual installation required)

### Project Setup

1. **Navigate to project directory**
   ```bash
   cd ~/src/python/template
   ```

2. **Run any uv command to initialize the virtual environment**
   ```bash
   uv run pytest --version
   ```
   This creates `.venv/` and installs all dependencies automatically.

3. **Verify installation**
   ```bash
   uv run pytest -v
   ```
   All 12 tests should pass.

## Running Tests

```bash
uv run pytest -v              # Run all tests with verbose output
uv run pytest tests/          # Run tests in specific directory
uv run pytest -k "test_add"   # Run tests matching pattern
```

## CLI Usage

Run the command-line interface:

```bash
uv run python -m template.cli.main
```

Output:
```
Template CLI - Welcome!
This is a sample CLI application.
```

### Future CLI Features

- [ ] Add argument parsing with argparse
- [ ] Implement calculator operations via CLI
- [ ] Add data processing commands
- [ ] Support for JSON output format

## MCP Server Usage

The MCP module provides a framework for exposing tools to AI agents:

```python
from template.mcp.server import MCPServer, SampleTool

# Create server
server = MCPServer("my-server")

# Register a tool
tool = SampleTool("calculator")
server.register_handler("add", tool.execute)

# Handle requests
result = server.handle_request("add", a=2, b=3)
```

### Future MCP Features

- [ ] Integrate with actual MCP protocol library
- [ ] Add engine tools (Calculator operations)
- [ ] Expose data processing capabilities
- [ ] Support for streaming responses

## REST API Usage

### Start the Server

```bash
uv run --with fastapi uvicorn template.rest_api.app:app --reload
```

The API will be available at `http://localhost:8000`

### Available Endpoints

- **GET /** - Welcome message
- **GET /items** - List all items
- **GET /items/{id}** - Get specific item
- **POST /items** - Create new item
- **DELETE /items/{id}** - Delete item

### Interactive API Documentation

Once running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`
- OpenAPI JSON: `http://localhost:8000/openapi.json`

### Example Usage

```bash
# Create an item
curl -X POST http://localhost:8000/items \
  -H "Content-Type: application/json" \
  -d '{"name": "Widget", "price": 9.99}'

# List all items
curl http://localhost:8000/items
```

### Future REST API Features

- [ ] Add authentication/authorization
- [ ] Database integration (SQLite, PostgreSQL)
- [ ] Pagination for large datasets
- [ ] Input validation and error handling improvements
- [ ] Rate limiting

## Development Workflow

### Adding New Dependencies

```bash
# Add runtime dependency
uv add fastapi

# Add dev dependency
uv add --group dev pytest-cov
```

### Running with Specific Python Version

```bash
# Use specific Python version (automatically downloaded if needed)
uv run --python 3.11 pytest
```

### Code Formatting and Linting (Future)

```bash
# Add ruff for linting
uv add --group dev ruff

# Run linter
uv run ruff check .

# Format code
uv run ruff format .
```

## Project Configuration

All project settings are in `pyproject.toml`:

- **Dependencies**: `[dependency-groups]` section
- **Entry points**: `[project.scripts]` for CLI commands
- **Pytest config**: `[tool.pytest.ini_options]`
- **Build system**: `[build-system]` section

## Troubleshooting

### Virtual environment issues

```bash
# Remove and recreate
rm -rf .venv
uv run pytest --version
```

### Dependency conflicts

```bash
# Sync all dependencies
uv sync
```

### Python version issues

```bash
# List available Python versions
uv python list

# Install specific version
uv python install 3.11
```

## Next Steps

- Explore the engine module: `src/template/engine/calculator.py`
- Add your own tools to the MCP server
- Extend the REST API with new endpoints
- Write tests for new functionality in `tests/`
