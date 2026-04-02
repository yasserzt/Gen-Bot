# Lead Gen Bot

A Python script that generates 10 lead profiles with personalized outreach messages using OpenRouter's AI models.

## Features

- Generates realistic lead profiles across diverse industries
- Includes personalized outreach messages for each lead
- Saves results to a JSON file for easy integration with CRMs
- Uses OpenRouter with the free `qwen/qwen3.6-plus:free` model

## Requirements

- Python 3.10+
- `requests` Python package (pre-installed in most environments)

## Setup

```bash
pip install requests
```

## Usage

```bash
python lead_gen_bot.py
```

This will:
1. Connect to OpenRouter's API
2. Generate 10 lead profiles with names, titles, companies, industries, pain points, and personalized outreach messages
3. Display the results in the terminal
4. Save them to `leads_output.json`

## Output

The generated leads are displayed in the terminal and saved as `leads_output.json` with this structure:

```json
[
  {
    "name": "Jane Doe",
    "title": "VP of Sales",
    "company": "TechCorp",
    "industry": "SaaS",
    "pain_points": ["Manual data entry", "Low email response rates"],
    "outreach_message": "Hi Jane, ..."
  }
]
```

## Configuration

To customize the bot, edit these constants at the top of `lead_gen_bot.py`:

- `OPENROUTER_API_KEY` - Your OpenRouter API key
- `OPENROUTER_BASE_URL` - API base URL
- `MODEL` - The model to use
- `SYSTEM_PROMPT` / `USER_PROMPT` - Prompt templates
