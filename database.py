import os
from getopt import short_has_arg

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
                    t.ism,
                    g.nomi AS guruh
                FROM talaba t 
                JOIN guruh g ON t.guruh_id = g.id;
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
                        b.ball
                    FROM baho b 
                        JOIN fan f ON b.fan_id = f.id 
                    WHERE talaba_id = %s;"""
                        , (talaba_id,) )
            return {row['nomi']: row['ball'] for row in cur.fetchall()}
    finally:
        conn.close()


def talabalar_id(talaba_id: int):
    conn = ulanish()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""SELECT ism FROM talaba
                    WHERE id = %s;"""
                        , (talaba_id,) )
            ism = cur.fetchall()
            if not ism:
                return None
            return ism[0]['ism']
    finally:
        conn.close()


def talaba_insert(ism,yosh,shahar,guruh_id):
    conn = ulanish()
    try:
        with conn.cursor() as cur:
            cur.execute("INSERT INTO "
                        "talaba (ism, yosh,shahar, guruh_id) "
                        "VALUES(%s,%s,%s,%s) RETURNING id;",
                        (ism,yosh,shahar,guruh_id))
            yangi_id = cur.fetchone()[0]
            conn.commit()
            return yangi_id
    finally:
        conn.close()


def talaba_filter(talaba: str | None = None, guruh: str | None = None):
    conn = ulanish()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            sql = """
                SELECT 
                    t.ism,
                    g.nomi AS Guruh 
                FROM talaba t 
                JOIN guruh g ON t.guruh_id = g.id
            """
            shart = []
            qiymat = []
            if talaba is not None:
                shart.append("t.ism ILIKE %s")
                qiymat.append(f"%{talaba}%")
            if guruh is not None:
                shart.append("g.nomi ILIKE %s")
                qiymat.append(f"%{guruh}%")
            if shart:
                sql += " WHERE " + " AND ".join(shart)

            sql += " ORDER BY t.id;"

            cur.execute(sql,tuple(qiymat))
            return cur.fetchall()
    finally:
        conn.close()
