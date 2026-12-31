from pydantic import BaseModel, Field

class TalabaBase(BaseModel):
    ism: str = Field(..., min_length=1, description="Ism bo'sh bo'lmasligi kerak")
    yosh: int = Field(..., gt=0, le=120, description="Yosh 1 dan 120 gacha bo'lishi kerak")
    shahar: str = Field(..., min_length=1, description="Shahar bo'sh bo'lmasligi kerak")
    guruh_id: int = Field(..., gt=0, description="Guruh ID si noldan katta bo'lishi kerak")

class TalabaCreate(TalabaBase):
    pass


class TalabaUpdate(TalabaBase):
    ism: str | None = None
    yosh: int | None = None