import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

# 1. Bazaga ulanish
conn = psycopg2.connect(
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT")
)

# 2. Kursor yaratish
cursor = conn.cursor()

# 3. So'rov yuborish (talaba va guruhni JOIN qilish)
cursor.execute("""
    SELECT t.ism, g.nomi 
    FROM talaba AS t 
    JOIN guruh AS g ON t.guruh_id = g.id;
""")

# 4. Natijalarni olish
qatorlar = cursor.fetchall()

print(f"{'№':<4} {"Ism":<10} {"Guruh":<10}")
print("-" * 20)
for n, qator in enumerate(qatorlar, start=1):
   print(f"{n:<4} {qator[0]:<10} {qator[1]:<10}")