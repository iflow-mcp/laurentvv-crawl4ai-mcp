# Technical Context: MCP Web Crawler

## Core Technologies
- **Python 3.9+:** The primary programming language.
- **pip & `requirements.txt`:** Used for dependency management. Per user request, the `requirements.txt` file does not pin versions, meaning the latest versions of libraries will be installed.

## Key Libraries and Frameworks
- **`mcp`:** The core library for implementing the Machine Conversation Protocol server, enabling communication with AI assistants.
- **`crawl4ai`:** A powerful, asynchronous web crawling library designed for AI use cases. It handles the complexities of fetching and parsing web content.
- **`click`:** A command-line interface creation kit used to build the application's entry point with arguments and options.
- **`pytest`:** The framework used for running automated unit tests. Tests are located in the `tests/` directory.
- **`anyio` / `uvicorn` / `starlette`:** A set of asynchronous libraries used by the MCP server to handle different transport protocols like `stdio` and `sse`.

## Development Setup
1.  **Clone the repository.**
2.  **Create a virtual environment:** `python -m venv .venv`
3.  **Activate the environment.**
4.  **Install dependencies:** `pip install -r requirements.txt`

## Running the Application
The application is run from the command line via the `src/main.py` script.
```bash
# Example: Run with the default stdio transport
python -m src.main

# Example: Run with the SSE transport on a specific port
python -m src.main --transport sse --port 8080
```
Note the use of `python -m src.main` which ensures that Python treats the `src` directory as a package, allowing the relative imports to work correctly.

## Testing
Tests are run from the project root using `pytest`. The `PYTHONPATH` must be set to include the project root for the tests to find the `src` module.
```bash
PYTHONPATH=. pytest
```
