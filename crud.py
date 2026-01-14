from sqlalchemy.orm import Session
import models

def create_log(db: Session, input_text: str, result: str):
    log = models.PredictionLog(
        input_text=input_text,
        result=result
    )
    db.add(log)
    db.commit()
    db.refresh(log)
    return log

def get_logs(db: Session):
    return db.query(models.PredictionLog).all()