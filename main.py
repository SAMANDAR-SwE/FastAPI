from database import talabalar_select
from fastapi import FastAPI

app = FastAPI()

@app.get("/talabalar")
def get_talabalar():
    return talabalar_select()   # RealDictRow ro'yxati → JSON