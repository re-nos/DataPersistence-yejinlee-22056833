import pytest

from data_persistence.repository.order_repository import OrderRepository
from data_persistence.repository.sample_repository import SampleRepository
from data_persistence.storage.json_file_storage import JsonFileStorage


@pytest.fixture
def sample_repo(tmp_path):
    storage = JsonFileStorage(tmp_path / "samples.json")
    return SampleRepository(storage)


@pytest.fixture
def order_repo(tmp_path):
    storage = JsonFileStorage(tmp_path / "orders.json")
    return OrderRepository(storage)
