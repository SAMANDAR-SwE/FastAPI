from database import talabalar_select, talabalar_fan_id, talabalar_id
from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/talabalar")
def get_talabalar():
    return talabalar_select()

@app.get("/talaba/{talaba_id}")
def get_talaba_id(talaba_id: int):
    talaba = talabalar_fan_id(talaba_id)
    data = talabalar_id(talaba_id)
    if not talaba or not data:
        raise HTTPException(status_code=404, detail="Talaba topilmadi")
    return {"ism": data, "fanlar": talaba}