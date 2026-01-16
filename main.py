from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine, SessionLocal
from models import Base, PredictionLog
import joblib

app = FastAPI()

Base.metadata.create_all(bind=engine)

# Load ML artifacts
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/predict")
def predict(text: str, db: Session = Depends(get_db)):
    X = vectorizer.transform([text])
    prediction = model.predict(X)[0]

    log = PredictionLog(input_text=text)
    db.add(log)
    db.commit()

    return {
        "input": text,
        "prediction": int(prediction)
    }

@app.get("/health")
def health_check():
    return {"status": "ok"}
