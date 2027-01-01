Mana `README.md` fayliga **to‘liq nusxalab tashlashga tayyor** matn (hech qanday ortiqcha gap yo‘q, faqat README ichidagi kod):

```markdown
# Talabalar API (FastAPI + PostgreSQL)

Talabalar, fanlar, guruhlar va baholar bo‘yicha CRUD va filtr API.

## Texnologiyalar

- Python 3.14
- FastAPI
- PostgreSQL
- psycopg2 (`RealDictCursor`)
- Pydantic
```

## Ishga tushirish

1. Virtual muhitni yoqing:
   ```bash
   source venv/bin/activate
   ```

2. Kutubxonalarni o‘rnating:
   ```bash
   pip install -r requirements.txt
   ```

3. `.env` faylida quyidagilar bo‘lishi kerak:
   ```env
   DB_NAME=universitet
   DB_USER=postgres
   DB_PASSWORD=...
   DB_HOST=localhost
   DB_PORT=5432
   ```

4. Serverni ishga tushiring:
   ```bash
   uvicorn main:app --reload
   ```

5. Hujjat (Swagger UI): `http://127.0.0.1:8000/docs`

## Endpointlar

| Metod | Yo‘l | Tavsif | Parametrlar |
|---|---|---|---|
| GET | `/talabalar` | Talabalar ro‘yxati (filtr bilan) | `?talaba=`, `?guruh=` |
| GET | `/talaba/{id}` | Bitta talaba va uning fanlari | `id` (path) |
| POST | `/talaba` | Yangi talaba qo‘shish | JSON: `ism`, `yosh`, `shahar`, `guruh_id` |
| GET | `/fanlar` | Fanlar ro‘yxati (fakultet bo‘yicha filtr) | `?fakultet=` |
| GET | `/ball` | Baholar (filtr, max/min) | `?ball=`, `?shart=>= \| <= \| > \| < \| max \| min` |

## Status kodlar

- `200` — muvaffaqiyatli o‘qish
- `201` — yangi talaba yaratildi
- `400` — noto‘g‘ri so‘rov (masalan, mavjud bo‘lmagan `guruh_id`)
- `404` — talaba topilmadi
- `422` — Pydantic validatsiya xatosi (bo‘sh ism, yosh < 0 va h.k.)

## Foydali misollar

```bash
# Filtr bilan talabalar
curl "http://127.0.0.1:8000/talabalar?talaba=Ali&guruh=INF"

# Bitta talaba
curl "http://127.0.0.1:8000/talaba/1"

# Yangi talaba qo‘shish
curl -X POST "http://127.0.0.1:8000/talaba" \
  -H "Content-Type: application/json" \
  -d '{"ism":"Jasmina","yosh":20,"shahar":"Toshkent","guruh_id":1}'

# Fanlar bo‘yicha fakultet filtri
curl "http://127.0.0.1:8000/fanlar?fakultet=Informatika"

# 80 va undan yuqori baholar
curl "http://127.0.0.1:8000/ball?ball=80&shart=>="

# Eng yuqori ball
curl "http://127.0.0.1:8000/ball?shart=max"
```
