import re
import os
import sys
import urllib.parse
from datetime import datetime

from . import config

def sanitize_text(text):
    """
    Sanitize the input text by replacing known problematic characters with their
    ASCII equivalents and removing any other non-ASCII characters.
    This function is designed to be environment-independent.
    """
    if text is None:
        return ""
    if not isinstance(text, str):
        text = str(text)

    # Perform sanitization for all strings, regardless of system encoding
    replacements = {
        "\u2192": "->",  # Right arrow →
        "\u2190": "<-",  # Left arrow ←
        "\u2191": "^",   # Up arrow ↑
        "\u2193": "v",   # Down arrow ↓
        "\u2022": "*",   # Bullet •
        "\u2013": "-",   # En dash –
        "\u2014": "--",  # Em dash —
        "\u2018": "'",   # Left single quotation mark ‘
        "\u2019": "'",   # Right single quotation mark ’
        "\u201c": '"',   # Left double quotation mark “
        "\u201d": '"',   # Right double quotation mark ”
        "\u2026": "...", # Ellipsis …
        "\u00a0": " ",   # Non-breaking space
    }

    for char, replacement in replacements.items():
        text = text.replace(char, replacement)

    # Eliminate all other non-ASCII characters that might cause problems
    text = re.sub(r"[^\x00-\x7F]+", " ", text)
    return text

def generate_filename_from_url(url):
    """Generates a valid filename from a URL"""
    parsed_url = urllib.parse.urlparse(url)
    hostname = parsed_url.netloc.replace(".", "_")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"crawl_{hostname}_{timestamp}.md"

def get_results_directory():
    """Returns the path to the directory for storing results"""
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    results_dir = os.path.join(project_root, config.RESULTS_DIR_NAME)
    if not os.path.exists(results_dir):
        os.makedirs(results_dir)
    return results_dir

def remove_links_from_markdown(markdown_text):
    """
    Remove links and images from markdown text while preserving text and code indentation.
    """
    code_blocks = []
    def save_code_block(match):
        code = match.group(0)
        code_blocks.append(code)
        return f"__CODE_BLOCK_{len(code_blocks)-1}__"

    markdown_with_placeholders = re.sub(r'```[\s\S]*?```', save_code_block, markdown_text)
    text_without_links = re.sub(r'(?<!\!)\[([^\]]+)\]\([^)]+\)', r'\1', markdown_with_placeholders)
    text_without_images = re.sub(r'!\[[^\]]*\]\([^)]+\)', '', text_without_links)
    text_without_empty_lines = re.sub(r'\n\s*\n', '\n\n', text_without_images)
    text_without_extra_spaces = re.sub(r' {2,}', ' ', text_without_empty_lines)

    result = text_without_extra_spaces
    for i, code_block in enumerate(code_blocks):
        result = result.replace(f"__CODE_BLOCK_{i}__", code_block)

    return result
