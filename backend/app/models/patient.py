from sqlalchemy import Boolean, Column, ForeignKey, Integer, String, Text

from app.database import Base


class PatientProfile(Base):
    __tablename__ = "patient_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True, nullable=False)
    age = Column(Integer)
    gender = Column(String(20))
    phone = Column(String(20))
    address = Column(Text)
    medical_history = Column(Text)
    consent_accepted = Column(Boolean, default=False)
