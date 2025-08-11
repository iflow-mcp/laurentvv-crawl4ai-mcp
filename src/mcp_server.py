import sys
import traceback

import anyio
import mcp.types as types
from mcp.server.lowlevel import Server

from . import config, crawler, utils


def setup_app(app: Server):
    """Sets up the tool definitions for the MCP server."""

    @app.call_tool()
    async def crawl_tool(
        name: str, arguments: dict
    ) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:
        if name != "crawl":
            raise ValueError(f"Unknown tool: {name}")
        if "url" not in arguments:
            raise ValueError("Missing required argument 'url'")

        max_depth = arguments.get("max_depth", config.DEFAULT_MAX_DEPTH)
        include_external = arguments.get("include_external", config.DEFAULT_INCLUDE_EXTERNAL)
        verbose = arguments.get("verbose", config.DEFAULT_VERBOSE)
        output_file = arguments.get("output_file", None)

        try:
            result = await crawler.crawl_and_output_to_markdown(
                arguments["url"],
                max_depth=max_depth,
                include_external=include_external,
                verbose=verbose,
                output_file=output_file,
            )

            if result["error"]:
                return [
                    types.TextContent(type="text", text=f"Error: {result['error']}")
                ]

            file_path = result["file_path"]
            stats = result["stats"]

            # Create a summary message
            summary = f"""
## Crawl completed successfully
- URL: {arguments["url"]}
- Result file: {file_path}
- Duration: {stats["duration_seconds"]:.2f} seconds
- Pages processed: {stats["successful_pages"]} successful, {stats["failed_pages"]} failed,
  {stats.get("not_found_pages", 0)} not found (404), {stats.get("forbidden_pages", 0)} access forbidden (403)

You can view the results in the file: {file_path}
(Results are now stored in the 'crawl_results' folder of your project)
            """
            return [types.TextContent(type="text", text=summary)]
        except Exception as e:
            print(f"Error in crawl_tool: {e}", file=sys.stderr)
            print(traceback.format_exc(), file=sys.stderr)
            return [
                types.TextContent(type="text", text=f"Error: {utils.sanitize_text(str(e))}")
            ]

    @app.list_tools()
    async def list_tools() -> list[types.Tool]:
        return [
            types.Tool(
                name="crawl",
                description="Crawls a website and saves its content as structured markdown to a file",
                inputSchema={
                    "type": "object",
                    "required": ["url"],
                    "properties": {
                        "url": {
                            "type": "string",
                            "description": "URL to crawl",
                        },
                        "max_depth": {
                            "type": "integer",
                            "description": "Maximum crawling depth",
                            "default": config.DEFAULT_MAX_DEPTH,
                        },
                        "include_external": {
                            "type": "boolean",
                            "description": "Whether to include external links",
                            "default": config.DEFAULT_INCLUDE_EXTERNAL,
                        },
                        "verbose": {
                            "type": "boolean",
                            "description": "Enable verbose output",
                            "default": config.DEFAULT_VERBOSE,
                        },
                        "output_file": {
                            "type": "string",
                            "description": "Path to output file (generated if not provided)",
                            "default": None,
                        },
                    },
                },
            )
        ]


def run_server(port: int, transport: str):
    """Runs the MCP server with the specified transport."""
    app = Server("mcp-web-crawler")
    setup_app(app)

    if transport == "sse":
        from mcp.server.sse import SseServerTransport
        from starlette.applications import Starlette
        from starlette.routing import Mount, Route
        import uvicorn

        sse = SseServerTransport("/messages/")

        async def handle_sse(request):
            async with sse.connect_sse(
                request.scope, request.receive, request.send
            ) as streams:
                await app.run(
                    streams[0], streams[1], app.create_initialization_options()
                )

        starlette_app = Starlette(
            debug=True,
            routes=[
                Route("/sse", endpoint=handle_sse),
                Mount("/messages/", app=sse.handle_post_message),
            ],
        )

        uvicorn.run(starlette_app, host="127.0.0.1", port=port)
    else:
        from mcp.server.stdio import stdio_server

        async def arun():
            async with stdio_server() as streams:
                await app.run(
                    streams[0], streams[1], app.create_initialization_options()
                )

        anyio.run(arun)
