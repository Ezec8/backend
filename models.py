from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from database import Base 
from passlib.context import CryptContext


# creating context for pwd to determine hashing type and updates if needed 
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, index=True)
    password = Column(String)
    email = Column(String, index=True)

    notes = relationship("Note", back_populates="user")

    # hash the password once you recieve it 
    def set_password(self, plain_password: str):
        self.password = pwd_context.hash(plain_password)

    # verify password 
    def verify_password(self, plain_password: str) -> bool:
        return pwd_context.verify(plain_password, self.password)

class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    content = Column(String, index=True)
    created_at = Column(DateTime, server_default=func.now())

    user = relationship("User", back_populates="notes")