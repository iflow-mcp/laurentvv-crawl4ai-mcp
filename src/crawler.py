import os
import sys
import traceback
from datetime import datetime

from crawl4ai import AsyncWebCrawler, CrawlerRunConfig
from crawl4ai.content_scraping_strategy import LXMLWebScrapingStrategy
from crawl4ai.deep_crawling import BFSDeepCrawlStrategy

from . import utils


async def crawl_and_output_to_markdown(
    start_url: str,
    max_depth: int = 5,
    include_external: bool = False,
    verbose: bool = True,
    output_file: str = None,
) -> dict:
    """
    Crawl a website and save the results to a file

    Args:
        start_url: URL to crawl
        max_depth: Maximum crawl depth
        include_external: Include external links
        verbose: Display detailed information
        output_file: Output file path (automatically generated if None)

    Returns:
        A dictionary containing the file path and statistics
    """
    # Generate a filename if not specified
    if not output_file:
        # Use the project folder instead of the temporary folder
        output_file = os.path.join(
            utils.get_results_directory(), utils.generate_filename_from_url(start_url)
        )

    config = CrawlerRunConfig(
        deep_crawl_strategy=BFSDeepCrawlStrategy(
            max_depth=max_depth,
            include_external=include_external,
        ),
        scraping_strategy=LXMLWebScrapingStrategy(),
        verbose=verbose,
    )

    try:
        async with AsyncWebCrawler() as crawler:
            results = await crawler.arun(start_url, config=config)
            print(f"Crawled {len(results)} pages in total")

            # Create the parent folder if necessary
            os.makedirs(os.path.dirname(os.path.abspath(output_file)), exist_ok=True)

            # Call results_to_markdown and get the result
            return await results_to_markdown(results, output_file)
    except Exception as e:
        print(f"Error during crawling: {e}", file=sys.stderr)
        print(traceback.format_exc(), file=sys.stderr)
        return {
            "error": f"Crawling error: {str(e)}",
            "file_path": None,
            "stats": {
                "successful_pages": 0,
                "failed_pages": 0,
                "not_found_pages": 0,
                "forbidden_pages": 0,
                "duration_seconds": 0,
            },
        }


async def results_to_markdown(results: list, output_path: str) -> dict:
    """
    Convert crawl results to a markdown file

    Args:
        results: List of crawl results
        output_path: Output file path

    Returns:
        A dictionary containing statistics and operation status
    """
    stats = {
        "successful_pages": 0,
        "failed_pages": 0,
        "not_found_pages": 0,
        "forbidden_pages": 0,
        "start_time": datetime.now(),
    }

    try:
        with open(output_path, "w", encoding="utf-8") as md_file:
            for result in results:
                # Safe retrieval of content
                text_for_output = getattr(result, "markdown", None) or getattr(
                    result, "text", None
                )

                if not text_for_output:
                    print(f"No content found for {result.url} - Skipped")
                    stats["failed_pages"] += 1
                    continue

                # Check if it's an error page (404 or 403)
                if ("404 Not Found" in text_for_output or "403 Forbidden" in text_for_output) and "nginx" in text_for_output:
                    error_type = "404" if "404 Not Found" in text_for_output else "403"
                    print(f"{error_type} page detected and skipped: {result.url}")
                    if error_type == "404":
                        stats["not_found_pages"] += 1
                    else:
                        stats["forbidden_pages"] += 1
                    continue

                # Remove links from Markdown text
                text_for_output = utils.remove_links_from_markdown(text_for_output)

                # Structuring metadata
                metadata = {
                    "depth": result.metadata.get("depth", "N/A"),
                    "timestamp": datetime.now().isoformat(),
                    "title": result.metadata.get("title", "Untitled page"),
                }

                # Check if title contains error indicators
                error_indicators = ["404", "403", "Not Found", "Forbidden"]
                if any(indicator in metadata["title"] for indicator in error_indicators):
                    print(f"Page with error title detected and skipped: {result.url}")
                    if "404" in metadata["title"] or "Not Found" in metadata["title"]:
                        stats["not_found_pages"] += 1
                    else:
                        stats["forbidden_pages"] += 1
                    continue

                # Formatted writing with literal template
                md_content = f"""
# {metadata["title"]}

## URL
{result.url}

## Metadata
- Depth: {metadata["depth"]}
- Timestamp: {metadata["timestamp"]}

## Content
{text_for_output}

---
"""
                md_file.write(md_content)
                stats["successful_pages"] += 1

            # Display a summary at the end
            print(f"Valid pages processed: {stats['successful_pages']}")
            print(f"Error pages (403/404) skipped: {stats['not_found_pages'] + stats['forbidden_pages']}")

        # Finalize statistics
        stats["end_time"] = datetime.now()
        stats["duration_seconds"] = (
            stats["end_time"] - stats["start_time"]
        ).total_seconds()

        return {"file_path": output_path, "stats": stats, "error": None}

    except Exception as e:
        print(f"Error writing markdown file: {e}", file=sys.stderr)
        print(traceback.format_exc(), file=sys.stderr)
        return {"error": f"Writing error: {str(e)}", "file_path": None, "stats": stats}
