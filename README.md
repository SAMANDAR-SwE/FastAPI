# Talabalar API (FastAPI + PostgreSQL)

Universitet ma'lumotlari (talabalar, guruhlar, fanlar, baholar) bilan ishlaydigan oddiy API. Ma'lumotlarni o'qish, filtrlash va yangi talaba qo'shish mumkin.

## Texnologiyalar

- Python 3.14
- FastAPI va Uvicorn
- PostgreSQL
- psycopg2 (`RealDictCursor`)
- Pydantic
- python-dotenv

## Baza tuzilishi

Besh jadval: `fakultet`, `guruh`, `talaba`, `fan`, `baho`.

```
fakultet  <-  guruh  <-  talaba  ->  baho  <-  fan
```

- har guruh bitta fakultetga tegishli
- har talaba bitta guruhda o'qiydi
- `baho` jadvali talaba va fanni bog'laydi (bitta talaba ko'p fandan baho oladi)

## Ishga tushirish

1. Repozitoriyni yuklab oling va papkaga kiring.

2. Virtual muhit yarating va yoqing:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. Kutubxonalarni o'rnating:
   ```bash
   pip install -r requirements.txt
   ```

4. Bazani tayyorlang: PostgreSQL da `universitet` bazasini yarating va jadvallarni to'ldiring.

5. `.env.example` faylini `.env` ga nusxalang va o'z qiymatlaringizni yozing:
   ```env
   DB_NAME=universitet
   DB_USER=postgres
   DB_PASSWORD=parol_shu_yerda
   DB_HOST=localhost
   DB_PORT=5432
   ```
   `.env` fayli `.gitignore` da turadi va repozitoriyga yuklanmaydi.

6. Serverni ishga tushiring:
   ```bash
   uvicorn main:app --reload
   ```

7. Hujjat (Swagger UI): http://127.0.0.1:8000/docs

## Endpointlar

| Metod | Yo'l | Tavsif | Parametrlar |
|---|---|---|---|
| GET | `/talabalar` | Talabalar ro'yxati (ism va guruh) | `talaba`, `guruh` (ixtiyoriy filtr) |
| GET | `/talaba/{talaba_id}` | Bitta talaba va uning baholari | `talaba_id` (yo'lda) |
| POST | `/talaba` | Yangi talaba qo'shish | JSON: `ism`, `yosh`, `shahar`, `guruh_id` |
| GET | `/fanlar` | Fanlar ro'yxati | `fakultet` (ixtiyoriy filtr) |
| GET | `/ball` | Baholar ro'yxati | `ball`, `shart` (ixtiyoriy) |

### `/ball` da `shart` qiymatlari

| Qiymat | Ma'nosi |
|---|---|
| `>=` | `ball` dan katta yoki teng |
| `<=` | `ball` dan kichik yoki teng |
| `>` | `ball` dan katta |
| `<` | `ball` dan kichik |
| `max` | eng yuqori baho (bitta qator) |
| `min` | eng past baho (bitta qator) |
| bo'sh | `ball` ga teng |

## Status kodlari

| Kod | Ma'nosi |
|---|---|
| `200` | muvaffaqiyatli o'qish |
| `201` | yangi talaba yaratildi |
| `400` | noto'g'ri so'rov (masalan, mavjud bo'lmagan `guruh_id`) |
| `404` | talaba topilmadi |
| `422` | ma'lumot tekshiruvidan o'tmadi (masalan, `yosh` matn) |

## Misollar

Barcha talabalar:
```bash
curl "http://127.0.0.1:8000/talabalar"
```

Filtr bilan (ismida `Ali`, guruhi `INF` bilan boshlanadigan):
```bash
curl "http://127.0.0.1:8000/talabalar?talaba=Ali&guruh=INF"
```

Bitta talaba:
```bash
curl "http://127.0.0.1:8000/talaba/1"
```
Javob:
```json
{"ism": "Ali", "fanlar": {"Dasturlash": 90, "Matematika": 75, "Ingliz tili": 80}}
```

Yangi talaba qo'shish:
```bash
curl -X POST "http://127.0.0.1:8000/talaba" \
  -H "Content-Type: application/json" \
  -d '{"ism": "Jasmina", "yosh": 20, "shahar": "Toshkent", "guruh_id": 1}'
```
Javob:
```json
{"id": 13, "xabar": "Talaba muvaffaqiyatli qo'shildi"}
```

Fakultet bo'yicha fanlar:
```bash
curl "http://127.0.0.1:8000/fanlar?fakultet=Informatika"
```

Eng yuqori baho:
```bash
curl "http://127.0.0.1:8000/ball?shart=max"
```

80 va undan yuqori baholar (`>=` belgisi URL da kodlanadi):
```bash
curl --get --data-urlencode "ball=80" --data-urlencode "shart=>=" "http://127.0.0.1:8000/ball"
```

## Loyiha tuzilishi

```
FastAPI/
├── main.py            # endpointlar
├── database.py        # baza bilan ishlaydigan funksiyalar
├── schemas.py         # Pydantic modellari
├── requirements.txt   # kutubxonalar ro'yxati
├── .env.example       # .env uchun namuna (soxta qiymatlar)
└── README.md
```