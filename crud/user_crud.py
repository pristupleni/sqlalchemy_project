from models.user import User

def create_user(session, email):
    if "@" not in email:
        raise ValueError("Invalid email")

    user = User(email=email)
    session.add(user)
    session.commit()
    return user


def get_user_by_id(session, user_id):
    return session.get(User, user_id)


def get_user_by_email(session, email):
    return session.query(User).filter_by(email=email).first()


def update_user_email(session, user_id, new_email):
    user = get_user_by_id(session, user_id)
    if user:
        user.email = new_email
        session.commit()


def delete_user(session, user_id):
    user = get_user_by_id(session, user_id)
    if user:
        session.delete(user)
        session.commit()


def get_or_create(session, model, **kwargs):
    instance = session.query(model).filter_by(**kwargs).first()
    if instance:
        return instance
    instance = model(**kwargs)
    session.add(instance)
    session.commit()
    return instance