from sqlalchemy import update

from models import User, Product, Order

class OutOfStockError(Exception): pass
class InsufficientFundsError(Exception): pass

def create_order(session, user_id, product_id):
    with session.begin():
        if session.get(User, user_id) is None:
            raise LookupError("Пользователь не найден")

        product = session.get(Product, product_id, with_for_update=True)
        if product is None:
            raise LookupError("Товар не найден")
        price = product.price
        if product.stock <= 0:
            raise OutOfStockError("Товара нет в наличии")

        payment = session.execute(
            update(User)
            .where(User.id == user_id, User.balance >= price)
            .values(balance=User.balance - price)
        )
        if payment.rowcount == 0:
            raise InsufficientFundsError("Недостаточно средств")

        product.stock -= 1
        session.add(Order(user_id=user_id, product_id=product_id, amount=price))
