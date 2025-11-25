from sqlalchemy import Column, Integer, String, Text, DateTime
from .storage import Base

# Definicija tablice "posts"
class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    content = Column(Text)
    timestamp = Column(DateTime)