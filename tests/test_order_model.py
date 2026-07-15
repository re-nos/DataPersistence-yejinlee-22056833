from data_persistence.models.order import Order, OrderStatus


def test_to_dict_from_dict_roundtrip():
    order = Order(
        id="o1",
        sample_id="s1",
        customer_name="홍길동",
        quantity=10,
        status=OrderStatus.CONFIRMED,
        created_at="2026-01-01T00:00:00+00:00",
        updated_at="2026-01-02T00:00:00+00:00",
    )

    restored = Order.from_dict(order.to_dict())

    assert restored == order


def test_default_status_is_reserved():
    order = Order(sample_id="s1", customer_name="홍길동", quantity=1)

    assert order.status == OrderStatus.RESERVED


def test_to_dict_serializes_status_as_plain_string():
    order = Order(sample_id="s1", customer_name="홍길동", quantity=1)

    data = order.to_dict()

    assert data["status"] == "RESERVED"
    assert isinstance(data["status"], str)


def test_from_dict_missing_status_defaults_to_reserved():
    restored = Order.from_dict(
        {"sample_id": "s1", "customer_name": "홍길동", "quantity": 1}
    )

    assert restored.status == OrderStatus.RESERVED
