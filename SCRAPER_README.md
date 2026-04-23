# Campus Restaurant Menu Scraper

## Overview
A Python script that scrapes university restaurant websites, extracts menu information using AI (Azure OpenAI), and saves structured data in JSONL format.

## Features

✓ **Configuration Management**: Loads settings from `.env` file  
✓ **Excel Integration**: Reads university and restaurant URLs from `campus_restaurant_websites.xlsx`  
✓ **Web Scraping**: Uses httpx with proper user agents and 5-second timeout  
✓ **Text Extraction**: BeautifulSoup-based HTML to readable text conversion  
✓ **AI Menu Extraction**: Azure OpenAI API integration for intelligent menu parsing  
✓ **Error Resilience**: Skips failed sites, continues processing remaining sites  
✓ **Structured Output**: JSONL format with one JSON object per menu item  
✓ **Logging**: Comprehensive logging to `logs/` folder (scraper.log and errors.log)  
✓ **Async Processing**: Concurrent request handling for efficiency  

## Requirements

The project uses UV for dependency management. Required packages:

- **httpx** - HTTP client with asyncio support
- **beautifulsoup4** - HTML parsing
- **openai** - Azure OpenAI API client
- **openpyxl** - Excel file reading
- **python-dotenv** - Environment variable management
- **loguru** - Structured logging
- **pandas** - (added for potential future use)

All dependencies are specified in `pyproject.toml`.

## Setup

1. **Install dependencies** (if not already installed):
   ```bash
   uv sync
   ```

2. **Environment Configuration** (.env file):
   ```
   AZURE_FOUNDRY_API_KEY="your-api-key"
   AZURE_FOUNDRY_ENDPOINT="https://your-endpoint.openai.azure.com/openai/v1"
   AZURE_FOUNDRY_MODEL="gpt-5-nano"
   ```

3. **Excel File** (`campus_restaurant_websites.xlsx`):
   - Column A: University name
   - Column B: Campus name
   - Column C: Restaurant name
   - Column D: URL (required)
   - Column E: Language
   - Column F: Notes

## Usage

```bash
python scrape.py
```

The script will:
1. Load all websites from the Excel file
2. Fetch each webpage with a 5-second timeout
3. Extract readable text using BeautifulSoup
4. Send text to Azure OpenAI for menu extraction
5. Save results to `results/menus-YYYY-MM-DD.jsonl`
6. Log all actions and errors to `logs/` folder

## Output Format

Each menu item is saved as a single line in JSONL format:

```json
{
    "scrape_date": "2026-04-22 14:30:45",
    "url": "https://www.skku.edu/menu",
    "menu_date": "2026-04-22",
    "meal_type": "lunch",
    "meal_name": "간장돼지불고기",
    "price_krw": "8500",
    "university": "SKKU",
    "restaurant": "Faculty Cafeteria"
}
```

### Field Descriptions

- **scrape_date**: When the scraping was performed (YYYY-MM-DD HH:MM:SS)
- **url**: Source website URL
- **menu_date**: Menu date (date of scraping)
- **meal_type**: "breakfast", "lunch", "dinner", or "unknown"
- **meal_name**: Name of the dish (Korean dishes with confidence from AI)
- **price_krw**: Price in Korean Won (empty string if unknown)
- **university**: University name
- **restaurant**: Restaurant name

## Error Handling

- **Network timeouts**: Sites taking >5 seconds are skipped
- **Failed requests**: HTTP errors are logged and processing continues
- **Invalid meal data**: Empty meal names are filtered out
- **AI parsing errors**: Failed AI responses are logged, processing continues
- **All errors**: Logged to both console and `logs/errors.log`

## Logging

Logs are organized in the `logs/` folder:

- **scraper.log**: General operation logs (INFO level)
- **errors.log**: Error messages only

Each log entry includes timestamp and log level.

## AI Configuration

The script uses Azure OpenAI with these settings:
- **Temperature**: 0.3 (for more consistent menu extraction)
- **Validation**: Only includes items where meal_name confidence is high
- **Filtering**: Skips non-food items and random text

## Performance Notes

- Uses async/await for concurrent HTTP requests
- Limits extracted text to 5000 characters per page
- Writes results immediately to JSONL (no buffering)
- Logs progress for each website processed

## Troubleshooting

**Issue**: "ModuleNotFoundError" for any package  
**Solution**: Run `uv sync` to install/update dependencies

**Issue**: Azure API errors  
**Solution**: Verify `.env` file has correct API key, endpoint, and model name

**Issue**: No menus extracted  
**Solution**: Check `logs/errors.log` for AI parsing or network issues

**Issue**: Unicode errors on Windows  
**Solution**: The script handles UTF-8 encoding for Korean text correctly

## Files Generated

- `results/menus-YYYY-MM-DD.jsonl` - Menu data (JSONL format)
- `logs/scraper.log` - Operation logs
- `logs/errors.log` - Error logs

## License & Attribution

This scraper is configured to use environment variables and follows ethical web scraping practices with proper user agents and timeout handling.
