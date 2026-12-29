import os
import psycopg2
from dotenv import load_dotenv
from psycopg2.extras import RealDictCursor


load_dotenv()

def ulanish():
    return psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )


def talabalar_select():
    conn = ulanish()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""
                SELECT
                    t.ism       AS talaba,
                    f.nomi      AS fan,
                    g.nomi      AS guruh,
                    fa.nomi     AS fakultet,
                    b.ball      AS baho
                FROM baho b
                JOIN talaba    t  ON b.talaba_id   = t.id
                JOIN fan       f  ON b.fan_id      = f.id
                JOIN guruh     g  ON t.guruh_id    = g.id
                JOIN fakultet  fa ON g.fakultet_id = fa.id
                ORDER BY b.id;
            """)
            return cur.fetchall()
    finally:
        conn.close()


def talabalar_fan_id(talaba_id: int):
    conn = ulanish()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""SELECT 
                        f.nomi, 
                        f.soat, 
                        b.ball
                    FROM baho b 
                        JOIN fan f ON b.fan_id = f.id 
                    WHERE talaba_id = %s;"""
                        , (talaba_id,) )
            return cur.fetchall()
    finally:
        conn.close()



"""SELECT * 
    FROM talaba t 
        JOIN guruh g ON t.guruh_id = g.id 
        JOIN fakultet fa ON g.fakultet_id = fa.id 
        JOIN baho b ON b.talaba_id = t.id 
        JOIN fan f ON b.fan_id = f.id 
        WHERE id = 1;"""

"""
SELECT *                   
    FROM talaba t 
        JOIN baho b ON b.talaba_id = t.id 
        JOIN fan f ON b.fan_id = f.id 
        WHERE t.id = 1;
"""

"""
                SELECT
                    t.ism       AS talaba,
                    f.nomi      AS fan,
                    g.nomi      AS guruh,
                    fa.nomi     AS fakultet,
                    b.ball      AS baho
                FROM baho b
                JOIN talaba    t  ON b.talaba_id   = t.id
                JOIN fan       f  ON b.fan_id      = f.id
                JOIN guruh     g  ON t.guruh_id    = g.id
                JOIN fakultet  fa ON g.fakultet_id = fa.id
                WHERE t.id = %s;
            """