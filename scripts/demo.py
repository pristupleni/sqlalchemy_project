import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db.database import engine, Base, SessionLocal
from models.user import User
from models.profile import Profile
from models.course import Course
from crud.user_crud import *

def run():
    print("Создание базы...")
    Base.metadata.create_all(bind=engine)

    session = SessionLocal()

    print("\n=== CREATE ===")
    user1 = create_user(session, "john.doe@gmail.com")
    user2 = create_user(session, "anna.smith@gmail.com")

    profile1 = Profile(bio="Backend developer", user=user1)
    profile2 = Profile(bio="Frontend developer", user=user2)

    session.add_all([profile1, profile2])
    session.commit()

    course1 = Course(title="Python Basics", author=user1)
    course2 = Course(title="React Guide", author=user2)

    session.add_all([course1, course2])
    session.commit()

    # Many-to-Many
    user2.enrolled_courses.append(course1)
    user1.enrolled_courses.append(course2)
    session.commit()

    print("\n=== READ ===")
    print(get_user_by_id(session, 1))
    print(get_user_by_email(session, "anna.smith@gmail.com"))

    print("\n=== UPDATE ===")
    update_user_email(session, 1, "newemail@gmail.com")
    print(get_user_by_id(session, 1))

    print("\n=== RELATIONS ===")
    user = get_user_by_id(session, 1)
    print("Courses authored:", user.courses)
    print("Enrolled courses:", user.enrolled_courses)

    course = session.get(Course, 1)
    print("Students in course:", course.students)

    print("\n=== JOIN QUERY ===")
    users_in_python = session.query(User).join(User.enrolled_courses).filter(Course.title == "Python Basics").all()
    print(users_in_python)

    print("\n=== DELETE ===")
    delete_user(session, 2)

    session.close()


if __name__ == "__main__":
    run()