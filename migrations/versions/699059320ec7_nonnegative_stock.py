"""nonnegative stock

Revision ID: 699059320ec7
Revises:
Create Date: 2026-12-18 23:39:24.620775

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = '699059320ec7'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_check_constraint("ck_products_stock", "products", "stock >= 0")


def downgrade() -> None:
    op.drop_constraint("ck_products_stock", "products", type_="check")
