from sqlalchemy import Column, DateTime, ForeignKey, Integer, Numeric, String, func

from app.database import Base


class CaseImage(Base):
    __tablename__ = "images"

    id = Column(Integer, primary_key=True, index=True)
    case_id = Column(Integer, ForeignKey("cases.id"), nullable=False)
    file_url = Column(String, nullable=False)
    quality_score = Column(Numeric(5, 2))
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())
