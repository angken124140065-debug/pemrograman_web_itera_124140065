"""add category and product tables

Revision ID: add_category_product
Revises: cdc52372c3bc
Create Date: 2026-12-10
"""
from alembic import op
import sqlalchemy as sa

revision = "add_category_product"
down_revision = "cdc52372c3bc"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "categories",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("nama_kategori", sa.String(length=100), nullable=False),
        sa.Column("deskripsi", sa.Text(), nullable=True),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_categories")),
        sa.UniqueConstraint("nama_kategori", name=op.f("uq_categories_nama_kategori")),
    )
    op.create_table(
        "products",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column("nama_produk", sa.String(length=150), nullable=False),
        sa.Column("harga", sa.Numeric(12, 2), nullable=False),
        sa.Column("stok", sa.Integer(), nullable=False),
        sa.Column("category_id", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(
            ["category_id"], ["categories.id"],
            name=op.f("fk_products_category_id_categories"),
            ondelete="CASCADE",
        ),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_products")),
    )


def downgrade():
    op.drop_table("products")
    op.drop_table("categories")
