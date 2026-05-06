from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, Text, TIMESTAMP
from datetime import datetime

Base = declarative_base()

class VideoModel(Base):
    __tablename__ = "video"
    id = Column(Integer, primary_key=True, index=True)
    url = Column(Text, nullable=False)
    title = Column(Text)
    transcript = Column(Text)
    notes = Column(Text)
    created_at = Column(TIMESTAMP, default=datetime.utcnow)