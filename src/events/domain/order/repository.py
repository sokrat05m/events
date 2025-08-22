from src.events.domain.order.order import Order


class OrderRepository:
    def __init__(self):
        self._orders = []

    def add(self, order: Order) -> None:
        self._orders.append(order)
