from sqlalchemy import Column, Integer, String
from .database import Base

class LoginUser(Base):
    __tablename__ = "login_users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True)
    password = Column(String(255))
    role = Column(String(20))