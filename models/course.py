from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from db.database import Base
from models.association import enrollment_table

class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True)
    title = Column(String)

    author_id = Column(Integer, ForeignKey("users.id"))

    author = relationship("User", back_populates="courses")

    students = relationship(
        "User",
        secondary=enrollment_table,
        back_populates="enrolled_courses"
    )

    def __repr__(self):
        return f"<Course(title={self.title})>"