import asyncio
from crawl4ai import AsyncWebCrawler

# ============================================================
# Crawl4AI - Basic Single Page Crawl
# Install: pip install -U crawl4ai && crawl4ai-setup
# ============================================================

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(
            url="https://ai.pydantic.dev/",
        )
        print("=== Crawled Markdown Output ===\n")
        print(result.markdown[:2000])  # Print first 2000 chars

if __name__ == "__main__":
    asyncio.run(main())
