from sqlalchemy import Column, Integer, String, Text
from app.config.database import Base

class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)
    type = Column(String(10), nullable=False)         # lost / found
    description = Column(Text, nullable=False)
    photoUrl = Column(String(255), nullable=True)
    location = Column(String(255), nullable=False)
    status = Column(String(20), default="unclaimed")  # unclaimed / claimed
