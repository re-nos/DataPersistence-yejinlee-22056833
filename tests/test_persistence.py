from data_persistence.models.order import Order, OrderStatus
from data_persistence.models.sample import Sample
from data_persistence.repository.order_repository import OrderRepository
from data_persistence.repository.sample_repository import SampleRepository
from data_persistence.storage.json_file_storage import JsonFileStorage


def test_sample_data_survives_repository_restart(tmp_path):
    file_path = tmp_path / "samples.json"
    first_repo = SampleRepository(JsonFileStorage(file_path))
    created = first_repo.create(
        Sample(name="웨이퍼A", avg_production_time=12.0, current_stock=7)
    )

    restarted_repo = SampleRepository(JsonFileStorage(file_path))
    fetched = restarted_repo.get(created.id)

    assert fetched == created


def test_order_data_survives_repository_restart(tmp_path):
    file_path = tmp_path / "orders.json"
    first_repo = OrderRepository(JsonFileStorage(file_path))
    created = first_repo.create(
        Order(sample_id="s1", customer_name="홍길동", quantity=5, status=OrderStatus.CONFIRMED)
    )

    restarted_repo = OrderRepository(JsonFileStorage(file_path))
    all_orders = restarted_repo.get_all()

    assert len(all_orders) == 1
    assert all_orders[0] == created


def test_update_after_restart_persists_across_further_restarts(tmp_path):
    file_path = tmp_path / "samples.json"
    repo_a = SampleRepository(JsonFileStorage(file_path))
    created = repo_a.create(Sample(name="웨이퍼A", avg_production_time=1.0, current_stock=0))

    repo_b = SampleRepository(JsonFileStorage(file_path))
    repo_b.update(
        created.id,
        Sample(id=created.id, name="웨이퍼A", avg_production_time=1.0, current_stock=99),
    )

    repo_c = SampleRepository(JsonFileStorage(file_path))
    assert repo_c.get(created.id).current_stock == 99
