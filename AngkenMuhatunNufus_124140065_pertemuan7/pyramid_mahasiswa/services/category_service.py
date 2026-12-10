from ..models import Category


def get_all(session):
    return session.query(Category).order_by(Category.id).all()


def get_by_id(session, category_id):
    return session.query(Category).filter_by(id=category_id).first()


def create(session, data):
    category = Category(**data)
    session.add(category)
    session.flush()
    return category


def update(session, category, data):
    for key, value in data.items():
        setattr(category, key, value)
    session.flush()
    return category


def delete(session, category):
    session.delete(category)
    session.flush()
