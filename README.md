# Web Crawler MCP

[![English](https://img.shields.io/badge/lang-en-blue.svg)](README.md) [![中文](https://img.shields.io/badge/lang-zh-blue.svg)](lang/README.zh.md) [![हिंदी](https://img.shields.io/badge/lang-hi-blue.svg)](lang/README.hi.md) [![Español](https://img.shields.io/badge/lang-es-blue.svg)](lang/README.es.md) [![Français](https://img.shields.io/badge/lang-fr-blue.svg)](lang/README.fr.md) [![العربية](https://img.shields.io/badge/lang-ar-blue.svg)](lang/README.ar.md) [![বাংলা](https://img.shields.io/badge/lang-bn-blue.svg)](lang/README.bn.md) [![Русский](https://img.shields.io/badge/lang-ru-blue.svg)](lang/README.ru.md) [![Português](https://img.shields.io/badge/lang-pt-blue.svg)](lang/README.pt.md) [![Bahasa Indonesia](https://img.shields.io/badge/lang-id-blue.svg)](lang/README.id.md)

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)

A powerful web crawling tool that integrates with AI assistants via the MCP (Machine Conversation Protocol). This project allows you to crawl websites and save their content in a structured Markdown format.

This project has been refactored to follow modern Python best practices, including a modular `src` layout, a configuration file, and a test suite.

## 📋 Features

- Website crawling with configurable depth
- Support for internal and external links
- Generation of structured Markdown files
- Native integration with AI assistants via MCP
- Detailed crawl result statistics
- Error and not found page handling

## 🚀 Installation

### Prerequisites

- Python 3.9 or higher

### Installation Steps

1. Clone this repository:
```bash
git clone laurentvv/crawl4ai-mcp
cd crawl4ai-mcp
```

2. Create and activate a virtual environment:
```bash
# For Windows
python -m venv .venv
.venv\Scripts\activate

# For Linux/MacOS
python -m venv .venv
source .venv/bin/activate
```

3. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## 🔧 Configuration

### Application Configuration
Key parameters like default crawl depth and output directory can be configured in the `src/config.py` file.

### MCP Configuration for AI Assistants
To use this crawler with an AI assistant, configure your assistant's MCP settings file (e.g., `cline_mcp_settings.json`). The key change is to execute the project as a module (`src.main`).

```json
{
  "mcpServers": {
    "crawl": {
      "command": "PATH\\TO\\YOUR\\ENVIRONMENT\\.venv\\Scripts\\python.exe",
      "args": [
        "-m",
        "src.main"
      ],
      "workingDirectory": "PATH\\TO\\YOUR\\PROJECT",
      "disabled": false,
      "autoApprove": [],
      "timeout": 600
    }
  }
}
```
- Replace `PATH\\TO\\YOUR\\ENVIRONMENT` with the path to your Python virtual environment.
- Replace `PATH\\TO\\YOUR\\PROJECT` with the absolute path to the root of this project directory. **This is important for the module path to work correctly.**

#### Concrete Example (Windows)
```json
{
  "mcpServers": {
    "crawl": {
      "command": "C:\\Users\\User\\projects\\crawl4ai-mcp\\.venv\\Scripts\\python.exe",
      "args": [
        "-m",
        "src.main"
      ],
      "workingDirectory": "C:\\Users\\User\\projects\\crawl4ai-mcp",
      "disabled": false,
      "autoApprove": [],
      "timeout": 600
    }
  }
}
```

## 🖥️ Usage

### Usage with an AI Assistant (via MCP)
Once configured, you can use the crawler by asking your AI assistant to perform a crawl:
```
Can you crawl the website https://example.com with a depth of 2?
```

### Direct Usage (from Command Line)
You can also run the crawler directly from your terminal. This is useful for testing or stand-alone use.

```bash
# Run with the default stdio transport
python -m src.main

# Run with the SSE transport on a different port
python -m src.main --transport sse --port 8080
```
The application will listen for MCP messages on the specified transport.

## 🔬 Development & Testing

To run the automated tests, navigate to the project root directory and run `pytest`. You must set the `PYTHONPATH` to include the current directory.

```bash
PYTHONPATH=. pytest
```

## 📁 Result Structure

Crawl results are saved in the `crawl_results` folder at the root of the project. This can be changed in `src/config.py`.

## 🛠️ Available Parameters

The crawl tool accepts the following parameters via MCP:

| Parameter | Type | Description | Default Value |
|-----------|------|-------------|---------------|
| url | string | URL to crawl (required) | - |
| max_depth | integer | Maximum crawling depth | 2 (configurable) |
| include_external| boolean | Include external links | false (configurable) |
| verbose | boolean | Enable detailed output | true (configurable) |
| output_file | string | Output file path | automatically generated |

## 🤝 Contribution

Contributions are welcome! Please feel free to open an issue or submit a pull request.

## 📄 License

This project is licensed under the MIT License.
