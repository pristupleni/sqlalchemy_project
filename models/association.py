from sqlalchemy import Table, Column, Integer, ForeignKey
from db.database import Base

enrollment_table = Table(
    "enrollments",
    Base.metadata,
    Column("user_id", ForeignKey("users.id"), primary_key=True),
    Column("course_id", ForeignKey("courses.id"), primary_key=True)
)