"""
Downloader for scraping HTML content from university restaurant websites.
Uses loguru for comprehensive logging to /logs/downloader.log
"""

import os
import httpx
from pathlib import Path
from loguru import logger
import openpyxl
from bs4 import BeautifulSoup
import time

# Configure loguru to log to file
log_path = Path("logs") / "downloader.log"
log_path.parent.mkdir(exist_ok=True)

# Remove default handler and add file handler
logger.remove()
logger.add(
    str(log_path),
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {message}",
    level="INFO"
)
# Also log to console for immediate feedback
logger.add(
    lambda msg: print(msg.rstrip()),
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {message}",
    level="INFO"
)

logger.info("=== Downloader started ===")

# Create output directory for HTML files
html_dir = Path("html")
html_dir.mkdir(exist_ok=True)
logger.info(f"HTML output directory: {html_dir.absolute()}")

# Read Excel file
excel_file = Path("campus_restaurant_websites.xlsx")
if not excel_file.exists():
    logger.error(f"Excel file not found: {excel_file.absolute()}")
    exit(1)

logger.info(f"Reading Excel file: {excel_file.absolute()}")
wb = openpyxl.load_workbook(excel_file)
ws = wb.active
logger.info(f"Active worksheet: {ws.title}")

# Extract URLs from Excel file
urls = []
for row_idx, row in enumerate(ws.iter_rows(min_row=2, values_only=True), 2):  # Skip header row
    if len(row) > 3 and row[3]:  # Check if column D (index 3) has URL value
        url = row[3].strip() if isinstance(row[3], str) else str(row[3])
        # Use university name (column A) and campus name (column B) for the output file name
        university = row[0].strip() if row[0] and isinstance(row[0], str) else "Unknown"
        campus = row[1].strip() if row[1] and isinstance(row[1], str) else ""
        name = f"{university}_{campus}" if campus else university
        urls.append((url, name))
        logger.info(f"Found URL {row_idx}: {name} -> {url}")

if not urls:
    logger.warning("No URLs found in Excel file")
    exit(1)

logger.info(f"Total URLs to download: {len(urls)}")

# Download and save HTML for each URL
successful_downloads = 0
failed_downloads = 0

for url, name in urls:
    try:
        logger.info(f"Starting download: {name} from {url}")
        
        # Download with timeout and headers
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        
        with httpx.Client(timeout=10.0) as client:
            response = client.get(url, headers=headers, follow_redirects=True)
            response.raise_for_status()
        
        logger.info(f"Downloaded successfully: {name} (Status: {response.status_code}, Size: {len(response.content)} bytes)")
        
        # Parse HTML to check for menu content
        soup = BeautifulSoup(response.content, "html.parser")
        text_content = soup.get_text(separator=" ", strip=True).lower()
        
        # Look for common menu-related keywords
        menu_keywords = [
            "menu", "음식", "음료", "가격", "가", "원", "밥", "국",
            "제공", "식사", "점심", "저녁", "조식", "조반", "price",
            "meal", "food", "drink", "한끼", "끼니", "식", "main",
            "course", "dish", "price", "₩", "usd", "won", "kw"
        ]
        
        found_keywords = [kw for kw in menu_keywords if kw in text_content]
        
        if found_keywords:
            logger.info(f"Menu keywords found in {name}: {found_keywords[:5]}")
        else:
            logger.warning(f"No menu keywords detected in {name} - content might not be a menu page")
        
        # Save HTML file
        safe_name = "".join(c if c.isalnum() or c in ('-', '_') else '_' for c in name)
        output_file = html_dir / f"{safe_name}.html"
        
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(response.text)
        
        logger.info(f"Saved HTML to: {output_file.absolute()}")
        successful_downloads += 1
        
        # Brief delay to avoid overwhelming server
        time.sleep(1)
        
    except httpx.HTTPError as e:
        logger.error(f"HTTP error downloading {name}: {e}")
        failed_downloads += 1
    except Exception as e:
        logger.error(f"Error processing {name}: {e}")
        failed_downloads += 1

logger.info("=== Download Summary ===")
logger.info(f"Successful downloads: {successful_downloads}")
logger.info(f"Failed downloads: {failed_downloads}")
logger.info(f"Total attempted: {len(urls)}")
logger.info(f"HTML files saved to: {html_dir.absolute()}")

# List downloaded files
html_files = list(html_dir.glob("*.html"))
logger.info(f"Total HTML files in directory: {len(html_files)}")
for html_file in sorted(html_files):
    file_size = html_file.stat().st_size
    logger.info(f"  - {html_file.name} ({file_size} bytes)")

logger.info("=== Downloader completed ===")
