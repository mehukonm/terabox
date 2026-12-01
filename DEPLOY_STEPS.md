# Beta Bot Hub - Heroku / Railway deploy (Hinglish)

## 1. Variables (sirf ye bharne hain)

| Variable | Kahan se | Required |
|---|---|---|
| `API_ID` | my.telegram.org -> API development tools | Haan |
| `API_HASH` | same app ka (32 characters) | Haan |
| `BOT_TOKEN` | @BotFather | Haan |
| `ADMIN_IDS` | aapka Telegram numeric id (comma se multiple) | Haan |
| `TERABOX_API_URL` | aapka TeraBox worker URL | Haan |
| `MONGODB_URI` | MongoDB Atlas (recommended) | Nahi |
| `PAYMENT_API_KEY` | payment gateway key | Nahi |
| `PLAYMAST_API_TOKEN` | PlayMast token | Nahi |
| `WEB_SECRET` | koi bhi random text (Heroku par auto generate) | Nahi |

Channel/group/log IDs already default mein set hain (`CHANNEL_USERNAME`, `GROUP_USERNAME`, `UPDATES_CHANNEL`, `LOG_GROUP_ID`, `PAYMENT_LOG_GROUP_ID`, `DATA_LOG_GROUP_ID`). Inhe change karna ho to Variables mein override karein.

`PORT` aur `BASE_URL` Heroku/Railway khud handle karte hain.

## 2. Heroku
1. Heroku par new app banayein, GitHub repo connect karein.
2. Settings -> Config Vars mein upar wali variables daalein.
3. Deploy branch chalayein. Worker ke liye Resources mein `web` dyno ON rakhein.

## 3. Railway
1. New Project -> Deploy from GitHub repo.
2. Repo root deploy hoga (root `Dockerfile` use hoga). Agar root directory `telegram-bot` set karein to wahan ka `Dockerfile` use hoga.
3. Variables tab mein variables daalein. Networking mein public domain generate karein.

## 4. Important
- Telegram par bot ka token ya API_HASH kabhi public GitHub par na daalein. Agar pehle se public hua hai to @BotFather se `/revoke` karke naya token lein, aur my.telegram.org se API_HASH reset karein.
- Bot ko sab channels/groups mein ADMIN banayein.
- Heroku/Railway ka disk temporary hai. SQLite data restart par chala jayega, isliye `MONGODB_URI` lagayein.

## 5. Local / VPS
`telegram-bot/.env` file mein values bharein, phir:
```
cd telegram-bot
pip install -r requirements.txt
python3 bot.py
```
