from marshmallow import Schema, fields, validate


class CategoryInputSchema(Schema):
    nama_kategori = fields.String(required=True, validate=validate.Length(min=2, max=100))
    deskripsi = fields.String(load_default=None, allow_none=True)


class CategoryOutputSchema(Schema):
    id = fields.Integer()
    nama_kategori = fields.String()
    deskripsi = fields.String(allow_none=True)
