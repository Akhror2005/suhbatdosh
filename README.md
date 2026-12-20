# AI Companion backend

Django poydevori: foydalanuvchilar, personajlar, suhbatlar, Energy/Coins wallet, topshiriqlar, referallar va galereya unlocklari.

## Lokal ishga tushirish

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Admin: http://127.0.0.1:8000/admin/

## Telegram va AI ulanishi

1. `.env.example` nusxasini `.env` qilib, `TELEGRAM_BOT_TOKEN` va `OPENAI_API_KEY` qiymatlarini kiriting. BotFather’dan bot tokeni, OpenAI platformasidan API key olinadi. Kalitlarni chatga yubormang va repoga qo‘shmang; `.env` Git tomonidan e’tiborsiz qoldiriladi.
2. Telegram botingizda Mini App URL ni internetda ochiq HTTPS manzilga o‘rnating. Telegram Mini App frontend `Telegram.WebApp.initData` qiymatini backendga yuboradi.
3. Backend `POST /api/auth/telegram/` endpointida imzoni tekshiradi va JWT qaytaradi.
4. `GET /api/auth/me/`, `GET /api/characters/` va `POST /api/chat/` JWT bilan ishlaydi. Chat body: `{ "character_id": 1, "message": "Salom", "conversation_id": 1 }`; yangi chat uchun `conversation_id`ni tashlab yuboring.
5. Admin panelda personaj yarating va system prompt kiriting. AI kaliti bo‘lmasa chat endpoint ishlamaydi.

`AI_ENERGY_COST` standart holatda `0`, chunki xabar uchun Energy narxi hali tasdiqlanmagan. Sinov qoidasi tanlangach qiymatini muhitda belgilang. Telegram haqiqiy bot webhooki, obuna tekshiruvi va to‘lovlar keyingi integratsiya bosqichidir.

## Web / Telegram Mini App interfeysi

```powershell
cd web
Copy-Item .env.local.example .env.local
npm install
npm run dev
```

Brauzerda http://localhost:3000 oching. Web ro‘yxatdan o‘tish/kirish mavjud. Telegram botdagi Mini App URL esa `https://...` manzil bo‘lishi shart; o‘sha sahifa Telegram `initData`ni backendga yuboradi. Backend manzilini `web/.env.local` ichidagi `NEXT_PUBLIC_API_URL` bilan sozlang, backend CORS allowlistiga esa `CORS_ALLOWED_ORIGINS` qo‘shing.

SQLite standart holatda ishlaydi. PostgreSQL uchun `DB_ENGINE=postgres`, `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST` va `POSTGRES_PORT` muhit o‘zgaruvchilarini belgilang. Ishlab chiqarishda `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=false`, `DJANGO_ALLOWED_HOSTS` sozlanishi shart.

## Hozirgi iqtisodiy qoidalar

- Yangi foydalanuvchining Coins balansi: 0.
- Kunlik Energy mukofoti: 2.
- Muvaffaqiyatli referral: taklif qiluvchiga 2 Coins va 6 Energy.
- Kanal topshirig‘i: obuna serverda tekshirilgandan so‘ng 5 Coins.
- Rasmni birinchi marta ochish: 5 Coins; qayta ochish bepul.
- AI xabarining Energy sarfi hali tajribada aniqlanadi.

Balans o‘zgarishlari `wallets.services.change_balance` orqali yoziladi. Ushbu xizmatga faqat serverdagi ishonchli biznes qoidalaridan murojaat qilish kerak.

## Frontendni ishga tushirish

Node.js talab qilinmaydi. `python manage.py runserver` buyrug‘ini loyiha ildizida bajaring. Login yoki ro‘yxatdan o‘tish formasi yo‘q: foydalanuvchi Telegram Mini App `initData` orqali avtomatik aniqlanadi. Oddiy brauzerda faqat Telegram’dan ochish yo‘riqnomasi chiqadi. Mini App URL’ni HTTPS manzil orqali bot sozlamasiga joylashtiring. Eski `web/` papkasi endi ishga tushirish uchun kerak emas.

## HOKAS + GitHub deploy

1. Loyihani GitHub’ga push qiling. `.env` va `db.sqlite3` repoga kirmasligi kerak.
2. HOKAS’da **yangi Python web server** ochib GitHub repository’ni ulang. Ishlayotgan Telegram bot serveriga deploy qilmang; Python web app’ni alohida server/container sifatida yarating.
3. HOKAS environment variables’da quyidagilarni belgilang: `DJANGO_SECRET_KEY` (uzun tasodifiy qiymat), `DJANGO_DEBUG=false`, `HOKAS_HOSTNAME` (HOKAS bergan host, protokolsiz), `TELEGRAM_BOT_TOKEN`, `OPENAI_API_KEY`, `OPENAI_MODEL=gpt-4o-mini`, `AI_ENERGY_COST=0`. Kalitlarni GitHub’ga yozmang.
4. HOKAS start command:

```sh
python manage.py migrate && python manage.py collectstatic --noinput && gunicorn config.wsgi:application --bind 0.0.0.0:${PORT:-8000} --workers 2 --timeout 120
```

5. HOKAS bergan HTTPS URL’ni oching. `/api/health/` `status: ok` qaytarishi kerak. So‘ng shu URL’ni mavjud Telegram botdagi Web App tugmasiga ulang.

HOKAS Free serverlari resurs/uptime cheklovlariga ega bo‘lishi mumkin. Real foydalanuvchilar uchun Django ma’lumotlar bazasining doimiy saqlanishini tekshiring: hozirgi lokal default SQLite bo‘lib, qayta yaratiladigan container diskida ma’lumot yo‘qolishi mumkin. Barqaror ishlatishdan avval HOKAS persistent storage yoki PostgreSQL’ni ulang.
