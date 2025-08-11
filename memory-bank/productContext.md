# Product Context: MCP Web Crawler

## The Problem
AI assistants often need to access and understand the content of websites to answer user questions or perform tasks. Manually browsing websites is inefficient and not a scalable solution for an AI. A programmatic, reliable way to fetch and structure web content is required.

## The Solution
The MCP Web Crawler provides a dedicated tool that can be called by an AI assistant to perform web crawls. It solves the core problem by:

1.  **Automating Content Extraction:** It navigates websites automatically, following links and extracting content from pages.
2.  **Structuring Data:** It converts the unstructured content of web pages into clean, structured Markdown files. This format is ideal for language models to process and understand.
3.  **Providing a Clear Interface:** By using the Machine Conversation Protocol (MCP), it exposes a simple, tool-based interface (`crawl_tool`) that AI assistants can easily use, passing parameters like the target URL and crawl depth.

## User Experience Goals
The intended user experience is for the AI assistant's user. When a user asks a question that requires web content, the assistant can transparently use this tool in the background.

- **For the end-user:** The experience should be seamless. They ask a question, and the AI provides an answer, powered by the crawler's data.
- **For the AI developer:** The tool should be easy to configure, reliable, and provide clear feedback on the success or failure of a crawl operation. The structured output should be predictable and easy to parse.
