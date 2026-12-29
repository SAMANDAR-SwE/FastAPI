from http.client import HTTPException

from pip._internal.cli import status_codes

from database import talabalar_select, talabalar_fan_id
from fastapi import FastAPI

app = FastAPI()

@app.get("/talabalar")
def get_talabalar():
    return talabalar_select()


@app.get("/talaba/{talaba_id}")
def get_talaba_id(talaba_id: int):
    talaba = talabalar_fan_id(talaba_id)
    if not talaba:
        raise HTTPException(status_codes=404, detail="Talaba topilmadi")
    return talaba