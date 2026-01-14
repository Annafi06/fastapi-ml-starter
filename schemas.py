from pydantic import BaseModel

class PredictionCreate(BaseModel):
    input_text: str

class PredictionResponse(BaseModel):
    id: int
    input_text: str
    result: str

    class Config:
        orm_mode = True