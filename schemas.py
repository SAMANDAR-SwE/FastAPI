from pydantic import BaseModel

class TalabaCreate(BaseModel):
    ism: str
    yosh: int
    shahar: str
    guruh_id: int


class TalabaUpdate(TalabaCreate):
    pass
