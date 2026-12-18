from sqlalchemy.exc import IntegrityError

from db import SessionLocal
from models import Product

with SessionLocal() as session:
    product = session.get(Product, 1)
    before = product.stock
    product.stock = -1
    try:
        session.flush()
    except IntegrityError as error:
        session.rollback()
        if error.orig.diag.constraint_name != "ck_products_stock":
            raise
        print("База отклонила остаток -1")
    else:
        session.rollback()
        raise RuntimeError("Нет ограничения на остаток")

    after = session.get(Product, 1).stock
    print(f"До проверки: {before}, после отката: {after}")
    assert before == after
