from pydantic import BaseModel

class Talaba (BaseModel):
    nomi : str
    yosh : int
    shahar : str | None = None
    guruh_id : int
