from marshmallow import Schema, fields, validate


class ProductInputSchema(Schema):
    nama_produk = fields.String(required=True, validate=validate.Length(min=2, max=150))
    harga = fields.Decimal(required=True, as_string=True, places=2, validate=validate.Range(min=0))
    stok = fields.Integer(required=True, validate=validate.Range(min=0))
    category_id = fields.Integer(required=True, validate=validate.Range(min=1))


class ProductOutputSchema(Schema):
    id = fields.Integer()
    nama_produk = fields.String()
    harga = fields.Decimal(as_string=True, places=2)
    stok = fields.Integer()
    category_id = fields.Integer()
    nama_kategori = fields.Method("get_category_name")

    def get_category_name(self, obj):
        return obj.category.nama_kategori if obj.category else None
