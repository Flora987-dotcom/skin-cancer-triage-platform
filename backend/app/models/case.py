from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Text, func

from app.database import Base


class Case(Base):
    __tablename__ = "cases"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    symptoms = Column(Text)
    lesion_duration = Column(String(100))
    itching = Column(Boolean, default=False)
    bleeding = Column(Boolean, default=False)
    family_history = Column(Boolean, default=False)
    status = Column(String(30), default="submitted")
    submitted_at = Column(DateTime(timezone=True), server_default=func.now())
