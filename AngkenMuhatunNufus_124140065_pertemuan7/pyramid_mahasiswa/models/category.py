from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from .meta import Base


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nama_kategori = Column(String(100), nullable=False, unique=True)
    deskripsi = Column(Text, nullable=True)

    products = relationship(
        "Product",
        back_populates="category",
        cascade="all, delete-orphan"
    )
