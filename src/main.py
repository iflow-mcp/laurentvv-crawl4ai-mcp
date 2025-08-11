import io
import os
import sys
import traceback
import click

from . import config, mcp_server

# Force UTF-8 usage for stdout/stderr
os.environ["PYTHONIOENCODING"] = "utf-8"
if sys.stdout.encoding != "utf-8":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
if sys.stderr.encoding != "utf-8":
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")

@click.command()
@click.option("--port", default=config.DEFAULT_MCP_PORT, help="Port to listen on for SSE")
@click.option(
    "--transport",
    type=click.Choice(["stdio", "sse"]),
    default=config.DEFAULT_MCP_TRANSPORT,
    help="Transport type",
)
def main(port: int, transport: str) -> int:
    """Main entry point for the MCP Web Crawler."""
    try:
        mcp_server.run_server(port, transport)
        return 0
    except Exception as e:
        print(f"Main error: {e}", file=sys.stderr)
        print(traceback.format_exc(), file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
