"""MCP (Model Context Protocol) implementations for the template project."""


class MCPServer:
    """A sample MCP server implementation."""

    def __init__(self, name: str = "template-mcp"):
        """Initialize the MCP server."""
        self.name = name
        self.handlers = {}

    def register_handler(self, tool_name: str, handler):
        """Register a handler for a tool."""
        self.handlers[tool_name] = handler

    def handle_request(self, tool_name: str, **kwargs):
        """Handle an incoming request."""
        if tool_name not in self.handlers:
            raise ValueError(f"Unknown tool: {tool_name}")
        return self.handlers[tool_name](**kwargs)


class SampleTool:
    """A sample MCP tool implementation."""

    def __init__(self, name: str):
        """Initialize the tool."""
        self.name = name

    def execute(self, **kwargs):
        """Execute the tool."""
        return {"tool": self.name, "status": "success", "args": kwargs}
