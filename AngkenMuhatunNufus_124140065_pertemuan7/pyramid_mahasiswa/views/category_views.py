from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError
from pyramid.view import view_config
from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound, HTTPConflict

from ..models import Category
from ..schemas.category_schema import CategoryInputSchema, CategoryOutputSchema
from ..services import category_service

input_schema = CategoryInputSchema()
output_schema = CategoryOutputSchema()


def read_input(request):
    try:
        return input_schema.load(request.json_body)
    except ValidationError as exc:
        raise HTTPBadRequest(json_body={"errors": exc.messages})


@view_config(route_name="category_list", request_method="GET", renderer="json")
def get_all(request):
    return output_schema.dump(category_service.get_all(request.dbsession), many=True)


@view_config(route_name="category_create", request_method="POST", renderer="json")
def create(request):
    data = read_input(request)
    duplicate = request.dbsession.query(Category).filter_by(nama_kategori=data['nama_kategori']).first()
    if duplicate:
        raise HTTPConflict(json_body={"error": "Nama kategori sudah digunakan"})
    try:
        category = category_service.create(request.dbsession, data)
        return output_schema.dump(category)
    except IntegrityError:
        raise HTTPConflict(json_body={"error": "Nama kategori sudah digunakan"})


@view_config(route_name="category_detail", request_method="GET", renderer="json")
def get_detail(request):
    category = category_service.get_by_id(request.dbsession, int(request.matchdict["id"]))
    if category is None:
        raise HTTPNotFound(json_body={"error": "Kategori tidak ditemukan"})
    return output_schema.dump(category)


@view_config(route_name="category_update", request_method="PUT", renderer="json")
def update(request):
    category = category_service.get_by_id(request.dbsession, int(request.matchdict["id"]))
    if category is None:
        raise HTTPNotFound(json_body={"error": "Kategori tidak ditemukan"})
    data = read_input(request)
    duplicate = request.dbsession.query(Category).filter(
        Category.nama_kategori == data['nama_kategori'],
        Category.id != category.id
    ).first()
    if duplicate:
        raise HTTPConflict(json_body={"error": "Nama kategori sudah digunakan"})
    try:
        return output_schema.dump(category_service.update(request.dbsession, category, data))
    except IntegrityError:
        raise HTTPConflict(json_body={"error": "Nama kategori sudah digunakan"})


@view_config(route_name="category_delete", request_method="DELETE", renderer="json")
def delete(request):
    category = category_service.get_by_id(request.dbsession, int(request.matchdict["id"]))
    if category is None:
        raise HTTPNotFound(json_body={"error": "Kategori tidak ditemukan"})
    category_service.delete(request.dbsession, category)
    return {"message": "Kategori berhasil dihapus"}
