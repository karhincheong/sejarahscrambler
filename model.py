from sqlalchemy import Column, String, JSON
from sqlalchemy.orm import relationship
from database import Base


class Question(Base):
    __tablename__ = "QUESTIONS"

    id = Column(String, primary_key=True)
    question_text = Column(String, nullable=False)
    options = Column(JSON, nullable=False)
    answer = Column(String, nullable=False)
    chapter = Column(String, nullable=False, index=True)
