from sqlalchemy import Column, Integer, String, Text
from .database import Base

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    age = Column(Integer)
    weight = Column(Integer)
    goal = Column(String)
    intensity = Column(String)


class WorkoutPlan(Base):

    __tablename__ = "plans"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    plan_text = Column(Text)