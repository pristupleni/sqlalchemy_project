from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from db.database import Base
from models.association import enrollment_table

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, nullable=False)

    profile = relationship("Profile", back_populates="user", uselist=False)
    courses = relationship("Course", back_populates="author")

    enrolled_courses = relationship(
        "Course",
        secondary=enrollment_table,
        back_populates="students"
    )

    def __repr__(self):
        return f"<User(email={self.email})>"