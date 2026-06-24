# Discord Bot - Teamer Ping Responder

A Discord bot that responds when a specific role is pinged.

## Setup Instructions

### 1. Deploy on Railway

1. Fork/clone this repository to GitHub
2. Go to [Railway.app](https://railway.app)
3. Click "New Project" → "Deploy from GitHub repo"
4. Select this repository
5. Railway will automatically detect and deploy

### 2. Environment Variables

Set these environment variables in Railway:

- `DISCORD_TOKEN`: Your Discord bot token

### 3. Getting Your Token

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Create a new application or select existing
3. Go to "Bot" section
4. Click "Reset Token" and copy the token
5. Add it as `DISCORD_TOKEN` in Railway variables

### 4. Bot Permissions

The bot needs these permissions:
- Read Messages/View Channels
- Send Messages
- Read Message History
- Mention Everyone

### Features

- Responds when a specific role (@Teamer Ping) is mentioned
- Configurable response message
- User-friendly replies

## Local Development

To run locally:

```bash
pip install -r requirements.txt
python botping.py