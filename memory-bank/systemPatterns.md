# System Patterns: MCP Web Crawler

## High-Level Architecture
The application is a command-line tool that launches an MCP server. This server listens for requests from an AI assistant, executes the crawl, and returns the results. The refactored architecture follows a modular, decoupled design.

```mermaid
graph TD
    A[AI Assistant] -- MCP Request --> B(MCP Server);
    B -- Calls --> C{Crawl Tool};
    C -- Uses --> D[Crawler Logic];
    D -- Fetches --> E[Websites];
    D -- Writes --> F[Markdown Files];
    C -- Returns Path & Stats --> B;
    B -- MCP Response --> A;
```

## Core Components (in `src/`)
1.  **`main.py` (Entry Point)**
    -   **Pattern:** Command-Line Interface (CLI)
    -   **Description:** Uses the `click` library to parse command-line arguments (`--port`, `--transport`). It is the main entry point of the application and is responsible for initiating the server.

2.  **`mcp_server.py` (Server Logic)**
    -   **Pattern:** Protocol Server
    -   **Description:** Contains all the logic for the Machine Conversation Protocol (MCP). It defines the `crawl` tool, its input schema, and handles the communication with the AI assistant. It orchestrates the crawling process by calling the `crawler` module.

3.  **`crawler.py` (Business Logic)**
    -   **Pattern:** Service Module
    -   **Description:** Encapsulates the core business logic of the application: crawling websites. It uses the `crawl4ai` library to perform the crawl and is responsible for processing the results and writing them to Markdown files. It is completely decoupled from the MCP server.

4.  **`utils.py` (Utility Functions)**
    -   **Pattern:** Helper/Utility Module
    -   **Description:** A collection of stateless helper functions used across the application, such as `sanitize_text` and `generate_filename_from_url`.

5.  **`config.py` (Configuration)**
    -   **Pattern:** Configuration Module
    -   **Description:** Provides a centralized location for all application settings and default values. This makes the application easier to configure and maintain without hardcoding values in the logic.

## Key Technical Decisions
- **Modularization:** The decision to break the single script into multiple modules improves separation of concerns, making the code easier to test, debug, and maintain.
- **Dependency Injection (Light):** The server logic in `mcp_server.py` calls functions from the `crawler.py` module. While not a full dependency injection framework, this separation allows the core crawling logic to be independent of the server protocol.
- **Environment-Independent Sanitization:** The `sanitize_text` function was refactored to remove its dependency on the system's default encoding, making it more robust and predictable across different environments.
