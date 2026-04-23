# Quick Start Guide

## 1. Setup (One-time)

```bash
# Ensure all dependencies are installed
uv sync
```

## 2. Run the Scraper

```bash
python scrape.py
```

## 3. Check Results

- **Output file**: `results/menus-YYYY-MM-DD.jsonl`
- **Logs**: `logs/scraper.log` and `logs/errors.log`

## What the Script Does

```
┌─────────────────────────────────────┐
│  Load .env Configuration            │
│  (API key, endpoint, model)         │
└────────────┬────────────────────────┘
             ↓
┌─────────────────────────────────────┐
│  Read Excel File                    │
│  (university, url, restaurant)      │
└────────────┬────────────────────────┘
             ↓
┌─────────────────────────────────────┐
│  For Each Website:                  │
│  1. Fetch page (5s timeout)         │
│  2. Extract readable text           │
│  3. Send to Azure OpenAI            │
│  4. Parse menu items                │
│  5. Save to JSONL                   │
└────────────┬────────────────────────┘
             ↓
┌─────────────────────────────────────┐
│  Output: menus-YYYY-MM-DD.jsonl     │
│  Format: One JSON per line          │
│  Contains: {                        │
│    scrape_date, url, menu_date,     │
│    meal_type, meal_name,            │
│    price_krw, university, restaurant│
│  }                                  │
└─────────────────────────────────────┘
```

## Example Output

```jsonl
{"scrape_date": "2026-04-22 14:30:45", "url": "https://www.skku.edu/menu", "menu_date": "2026-04-22", "meal_type": "lunch", "meal_name": "간장돼지불고기", "price_krw": "8500", "university": "SKKU", "restaurant": "Faculty Cafeteria"}
{"scrape_date": "2026-04-22 14:31:12", "url": "https://www.korea.ac.kr/menu", "menu_date": "2026-04-22", "meal_type": "dinner", "meal_name": "김치찌개", "price_krw": "6000", "university": "Korea University", "restaurant": "Student Center"}
```

## Features

- ✅ Robust error handling (skips failed sites)
- ✅ 5-second timeout per website
- ✅ Proper user agent to avoid blocking
- ✅ Immediate JSONL output (one line per item)
- ✅ Comprehensive logging
- ✅ AI-powered menu extraction
- ✅ Korean text support
- ✅ Empty/invalid meals filtered out
- ✅ Async processing for efficiency

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Missing packages | Run `uv sync` |
| API key error | Check `.env` file has correct credentials |
| No results extracted | Check `logs/errors.log` for details |
| Timeout errors | Some websites may be unreachable (logged) |
| Unicode errors | Already handled by script |

## Files Created

- `scrape.py` - Main scraper (259 lines)
- `SCRAPER_README.md` - Full documentation
- `QUICK_START.md` - This guide
- `results/menus-YYYY-MM-DD.jsonl` - Scraped data
- `logs/scraper.log` - General logs
- `logs/errors.log` - Error logs

## Environment Variables

From `.env`:
- `AZURE_FOUNDRY_API_KEY` - Your Azure OpenAI API key
- `AZURE_FOUNDRY_ENDPOINT` - Azure OpenAI endpoint URL
- `AZURE_FOUNDRY_MODEL` - Model name (e.g., gpt-5-nano)

## Data Sources

- **Input**: `campus_restaurant_websites.xlsx`
  - Columns: University, Campus, Restaurant, URL, Lang, Notes
  - 7 websites configured

- **Output**: `results/menus-YYYY-MM-DD.jsonl`
  - One JSON object per menu item
  - Includes all required fields

That's it! Run `python scrape.py` to start scraping.
