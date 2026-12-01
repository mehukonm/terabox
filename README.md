# Beta Bot Hub

TeraBox Video Downloader & Cloud Uploader Telegram bot.

[![Deploy to Heroku](https://www.herokucdn.com/deploy/button.svg)](https://www.heroku.com/deploy?template=https://github.com/mehukonm/terabox)
[![Deploy on Railway](https://railway.com/button.svg)](https://railway.com/new/github?repo=https://github.com/mehukonm/terabox)

Heroku button app.json file se variables poochega. Railway button repo connect karega, phir Variables tab mein values daalein.

## Features
- TeraBox video, audio and PDF delivery directly in Telegram
- Watch Now / Download Now web pages (stream mode hides the API)
- Free, Pro 7 Days, Pro 30 Days and Beta VIP plans with daily limits
- Auto payment verification through the payment gateway
- Referral system and force-join check for channel and group
- Auto-delete of media after a set time, plus watermarking
- MongoDB (recommended) or SQLite database

## Project structure
```
.
├── Procfile            # Heroku: runs the bot from telegram-bot/
├── app.json            # Heroku one-click deploy + variable list
├── railway.json        # Railway config (uses root Dockerfile)
├── Dockerfile          # Builds telegram-bot/ for Railway / Docker
├── runtime.txt         # Python version for Heroku
├── DEPLOY_STEPS.md     # Step-by-step deploy guide (Hinglish)
├── telegram-bot/       # The bot source code
│   ├── bot.py
│   ├── config.py       # Reads all settings from environment variables
│   ├── webserver.py
│   ├── database.py
│   ├── .env.example    # Template for local / VPS
│   └── requirements.txt
└── website/            # Frontend (Vite + React), separate app
```

## Quick start (Heroku / Railway)
1. Connect this repository to Heroku or Railway.
2. Add these variables in the dashboard:
   - `API_ID`, `API_HASH` (from my.telegram.org)
   - `BOT_TOKEN` (from @BotFather)
   - `ADMIN_IDS` (your numeric Telegram user id)
   - `TERABOX_API_URL` (your TeraBox download API)
3. Optional: `MONGODB_URI`, `PAYMENT_API_KEY`, `PLAYMAST_API_TOKEN`, `BASE_URL`.
4. Deploy. The bot needs to be an admin in the channel, group and log groups.

See [DEPLOY_STEPS.md](DEPLOY_STEPS.md) for the full guide.

## Local run
```bash
cd telegram-bot
cp .env.example .env     # fill in the values
pip install -r requirements.txt
python3 bot.py
```

## Security
- Never commit `.env`, `*.session` or `*.db` files. They are already in `.gitignore`.
- If a token or API hash was ever pushed publicly, revoke it in @BotFather and reset it at my.telegram.org.
- Secrets are read only from environment variables. Nothing secret is stored in code.
- 
