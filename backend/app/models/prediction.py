from sqlalchemy import Column, DateTime, ForeignKey, Integer, Numeric, String, func

from app.database import Base


class AIPrediction(Base):
    __tablename__ = "ai_predictions"

    id = Column(Integer, primary_key=True, index=True)
    case_id = Column(Integer, ForeignKey("cases.id"), nullable=False)
    predicted_class = Column(String(50), nullable=False)
    confidence = Column(Numeric(5, 2), nullable=False)
    triage_level = Column(String(20), nullable=False)
    model_version = Column(String(50))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
