from ..models import Product


def get_all(session):
    return session.query(Product).order_by(Product.id).all()


def get_by_id(session, product_id):
    return session.query(Product).filter_by(id=product_id).first()


def create(session, data):
    product = Product(**data)
    session.add(product)
    session.flush()
    return product


def update(session, product, data):
    for key, value in data.items():
        setattr(product, key, value)
    session.flush()
    return product


def delete(session, product):
    session.delete(product)
    session.flush()
