import pytest

from data_persistence.models.order import Order, OrderStatus


def test_create_assigns_id_when_missing(order_repo):
    order = Order(sample_id="s1", customer_name="홍길동", quantity=5)

    created = order_repo.create(order)

    assert created.id != ""
    assert created.status == OrderStatus.RESERVED


def test_get_returns_none_for_missing_id(order_repo):
    assert order_repo.get("no-such-id") is None


def test_update_changes_status(order_repo):
    created = order_repo.create(Order(sample_id="s1", customer_name="홍길동", quantity=5))

    updated = order_repo.update(
        created.id,
        Order(
            id=created.id,
            sample_id="s1",
            customer_name="홍길동",
            quantity=5,
            status=OrderStatus.CONFIRMED,
        ),
    )

    assert updated.status == OrderStatus.CONFIRMED
    assert order_repo.get(created.id).status == OrderStatus.CONFIRMED


def test_update_raises_lookup_error_for_missing_id(order_repo):
    with pytest.raises(LookupError):
        order_repo.update(
            "no-such-id", Order(sample_id="s1", customer_name="홍길동", quantity=5)
        )


def test_delete_returns_false_for_missing_id(order_repo):
    assert order_repo.delete("no-such-id") is False


def test_find_by_status_filters_matching_orders(order_repo):
    order_repo.create(Order(sample_id="s1", customer_name="홍길동", quantity=5))
    order_repo.create(
        Order(
            sample_id="s2",
            customer_name="김철수",
            quantity=3,
            status=OrderStatus.CONFIRMED,
        )
    )

    result = order_repo.find_by_status(OrderStatus.CONFIRMED)

    assert len(result) == 1
    assert result[0].customer_name == "김철수"
