import pytest
from webtest import TestApp
from pyramid.config import Configurator

from .models.meta import Base


@pytest.fixture
def api():
    settings = {"sqlalchemy.url": "sqlite:///:memory:"}
    with Configurator(settings=settings) as config:
        config.include("pyramid_mahasiswa.models")
        config.include("pyramid_mahasiswa.routes")
        config.scan("pyramid_mahasiswa.views")
        wsgi_app = config.make_wsgi_app()

    engine = wsgi_app.registry['dbsession_factory'].kw['bind']
    Base.metadata.create_all(engine)
    test_app = TestApp(wsgi_app)
    yield test_app
    Base.metadata.drop_all(engine)


def test_create_category(api):
    response = api.post_json(
        "/api/categories",
        {"nama_kategori": "Elektronik", "deskripsi": "Perangkat elektronik"},
        status=200,
    )
    assert response.json["nama_kategori"] == "Elektronik"
    assert response.json["id"] == 1


def test_create_product_with_category(api):
    category = api.post_json(
        "/api/categories",
        {"nama_kategori": "Aksesoris", "deskripsi": "Aksesoris komputer"},
    ).json

    response = api.post_json(
        "/api/products",
        {
            "nama_produk": "Mouse Wireless",
            "harga": "125000.00",
            "stok": 10,
            "category_id": category["id"],
        },
        status=200,
    )
    assert response.json["nama_produk"] == "Mouse Wireless"
    assert response.json["category_id"] == category["id"]
    assert response.json["nama_kategori"] == "Aksesoris"


def test_product_rejects_invalid_stock(api):
    category = api.post_json(
        "/api/categories",
        {"nama_kategori": "Komputer", "deskripsi": "Perangkat komputer"},
    ).json

    response = api.post_json(
        "/api/products",
        {
            "nama_produk": "Keyboard",
            "harga": "200000",
            "stok": -1,
            "category_id": category["id"],
        },
        status=400,
    )
    assert "errors" in response.json
