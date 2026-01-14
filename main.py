from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import SessionLocal, engine
import models, schemas, crud

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/predict", response_model=schemas.PredictionResponse)
def predict(data: schemas.PredictionCreate, db: Session = Depends(get_db)):
    fake_result = "positive"
    log = crud.create_log(db, data.input_text, fake_result)
    return log

@app.get("/logs")
def read_logs(db: Session = Depends(get_db)):
    return crud.get_logs(db)