# Telegram Duplicate Cleaner Bot

A simple Telegram bot that deletes duplicate messages within 24 hours to keep chats clean.

## Features
- Deletes repeated messages sent in the same chat.
- Duplicate detection based on SHA256 hash of message text.
- Auto-expires stored messages after 24 hours.
- Works in private chats and groups.

## Requirements
- Python 3.9+
- [python-telegram-bot v20.3](https://docs.python-telegram-bot.org/)

Install dependencies:
```bash
pip install -r requirements.txt
