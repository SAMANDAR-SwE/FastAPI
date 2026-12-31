from database import *
from fastapi import FastAPI, HTTPException
from schemas import TalabaCreate
app = FastAPI()


@app.get("/talaba/{talaba_id}")
def get_talaba_id(talaba_id: int):
    talaba = talabalar_fan_id(talaba_id)
    data = talabalar_id(talaba_id)
    if not talaba or not data:
        raise HTTPException(status_code=404, detail="Talaba topilmadi")
    return {"ism": data, "fanlar": talaba}

@app.post("/talaba", status_code=201)
def create_talaba(talaba: TalabaCreate):
    yangi_id = talaba_insert(
        talaba.ism,
        talaba.yosh,
        talaba.shahar,
        talaba.guruh_id
    )
    return {"id": yangi_id, "xabar": "Talaba muvaffaqiyatli qo'shildi"}

@app.get("/talabalar")
def get_talabalar(talaba: str | None = None, guruh: str | None = None):
    return talaba_filter(talaba=talaba, guruh=guruh)


@app.get("/fanlar")
def get_fakultet_filte(faklutet: str | None = None):
    return fakultet_filter(fakultet=faklutet)

@app.get("/ball")
def get_ball_filter(ball : int | None = None , shart : str | None = None):
    return baho_filter(ball=ball, shart= shart)



@app.post("/talaba", status_code=201)
def create_talaba(talaba: TalabaCreate):
    yangi_id = talaba_insert(
        talaba.ism,
        talaba.yosh,
        talaba.shahar,
        talaba.guruh_id
    )
    return {"id": yangi_id, "xabar": "Talaba muvaffaqiyatli qo'shildi"}