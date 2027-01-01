import os


import psycopg2
from dotenv import load_dotenv
from psycopg2._psycopg import cursor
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
                        LEFT JOIN fan f ON b.fan_id = f.id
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



def fakultet_filter(fakultet: str | None = None):
    conn = ulanish()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            sql = """
                SELECT
                    fan.nomi,
                    fan.soat,
                    fan.kredit
                FROM fan
                JOIN fakultet f ON fan.fakultet_id = f.id
            """
            qiymatlar = []

            if fakultet is not None:
                sql += " WHERE f.nomi ILIKE %s"
                qiymatlar.append(f"%{fakultet}%")

            sql += " ORDER BY fan.id;"
            cur.execute(sql,tuple(qiymatlar))
            return cur.fetchall()
    finally:
        conn.close()



def baho_filter(ball: int | None = None, shart: str | None = None):
    conn = ulanish()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            sql = ("""
                SELECT 
                    t.ism,
                    f.nomi, 
                    b.ball
                FROM baho b
                JOIN fan f ON b.fan_id = f.id
                JOIN talaba t ON b.talaba_id = t.id
            
            """
                   )
            shartlar = []
            qiymatlar = []

            # 1) >= yoki <= (yoki oddiy =) filtri
            if ball is not None:
                if shart == ">=":
                    shartlar.append("b.ball >= %s")
                elif shart == "<=":
                    shartlar.append("b.ball <= %s")
                elif shart == ">":
                    shartlar.append("b.ball > %s")
                elif shart == "<":
                    shartlar.append("b.ball < %s")
                else:
                    shartlar.append("b.ball = %s")
                qiymatlar.append(ball)

            if shartlar:
                sql += " WHERE " + " AND ".join(shartlar)

            # 2) max / min — ORDER BY + LIMIT bilan
            if shart == "max":
                sql += " ORDER BY b.ball DESC LIMIT 1;"
            elif shart == "min":
                sql += " ORDER BY b.ball ASC LIMIT 1;"
            else:
                sql += " ORDER BY b.id;"

            cur.execute(sql, tuple(qiymatlar))
            return cur.fetchall()
    finally:
        conn.close()



def talaba_insert(ism : str | None = None, yosh : int | None = None, shahar : str | None = None, guruh_id : int | None = None):
    conn = ulanish()
    try:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("""
                    INSERT INTO 
                    talaba (ism, yosh, shahar, guruh_id) 
                    VALUES(%s, %s, %s, %s) RETURNING id;
                    """
                    , (ism,yosh,shahar,guruh_id))
            yangi_id = cur.fetchone()
            conn.commit()
            return yangi_id

    except psycopg2.errors.ForeignKeyViolation:
        return None

    finally:
        conn.close()