from sqlalchemy import Column, Integer, String
from database import Base

class PredictionLog(Base):
    __tablename__ = "prediction_logs"

    id = Column(Integer, primary_key=True, index=True)
    input_text = Column(String, index=True)
    result = Column(String)