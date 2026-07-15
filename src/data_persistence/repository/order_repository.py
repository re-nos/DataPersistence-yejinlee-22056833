from data_persistence.models.order import Order, OrderStatus
from data_persistence.repository.base import JsonRepository


class OrderRepository(JsonRepository[Order]):
    def __init__(self, storage):
        super().__init__(storage, to_dict=Order.to_dict, from_dict=Order.from_dict)

    def find_by_status(self, status: OrderStatus) -> list[Order]:
        return self.find_by(lambda order: order.status == status)
