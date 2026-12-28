
# Watch Restock Monitor

A personal watch restock notification project using GitHub Actions and Telegram.

## Current features

- Telegram notification connection
- Watch wishlist stored in wishlist.json
- Persistent state file
- GitHub Actions manual test workflow
- No paid Python packages required

## Current limitations

Automatic stock detection is not active yet.

Retailer monitoring requires an authorised and reliable stock-data source. Do not use unauthorised scraping.

## Repository files

- wishlist.json: Watch models and retailer product links
- monitor.py: Notification and monitoring program
- state.json: Previous stock state
- requirements.txt: Python dependencies
- .github/workflows/monitor.yml: GitHub Actions workflow

## Managing watches

### Add a watch

Add a new watch entry inside the watches array in wishlist.json.

Include its exact model name and retailer product link.

### Pause a watch

Change:

"enabled": true

to:

"enabled": false

### Resume a watch

Change it back to:

"enabled": true

### Remove a watch

Delete its complete entry from wishlist.json.

## Telegram secrets

The following GitHub Actions repository secrets are required:

- TELEGRAM_BOT_TOKEN
- TELEGRAM_CHAT_ID

Never publish these credentials.

## Future improvements

- Authorised retailer stock integrations
- Back-in-stock notifications
- Multiple retailer support
- HMT watch support
- Duplicate notification prevention
- Dynamic wishlist management
