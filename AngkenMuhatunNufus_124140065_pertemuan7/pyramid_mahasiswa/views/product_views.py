from marshmallow import ValidationError
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound

from ..models import Category
from ..schemas.product_schema import ProductInputSchema, ProductOutputSchema
from ..services import product_service

input_schema = ProductInputSchema()
output_schema = ProductOutputSchema()


def read_input(request):
    try:
        data = input_schema.load(request.json_body)
    except ValidationError as exc:
        raise HTTPBadRequest(json_body={"errors": exc.messages})
    category = request.dbsession.query(Category).filter_by(id=data["category_id"]).first()
    if category is None:
        raise HTTPBadRequest(json_body={"errors": {"category_id": ["Kategori tidak ditemukan"]}})
    return data


@view_config(route_name="product_list", request_method="GET", renderer="json")
def get_all(request):
    return output_schema.dump(product_service.get_all(request.dbsession), many=True)


@view_config(route_name="product_create", request_method="POST", renderer="json")
def create(request):
    product = product_service.create(request.dbsession, read_input(request))
    return output_schema.dump(product)


@view_config(route_name="product_detail", request_method="GET", renderer="json")
def get_detail(request):
    product = product_service.get_by_id(request.dbsession, int(request.matchdict["id"]))
    if product is None:
        raise HTTPNotFound(json_body={"error": "Produk tidak ditemukan"})
    return output_schema.dump(product)


@view_config(route_name="product_update", request_method="PUT", renderer="json")
def update(request):
    product = product_service.get_by_id(request.dbsession, int(request.matchdict["id"]))
    if product is None:
        raise HTTPNotFound(json_body={"error": "Produk tidak ditemukan"})
    return output_schema.dump(product_service.update(request.dbsession, product, read_input(request)))


@view_config(route_name="product_delete", request_method="DELETE", renderer="json")
def delete(request):
    product = product_service.get_by_id(request.dbsession, int(request.matchdict["id"]))
    if product is None:
        raise HTTPNotFound(json_body={"error": "Produk tidak ditemukan"})
    product_service.delete(request.dbsession, product)
    return {"message": "Produk berhasil dihapus"}
