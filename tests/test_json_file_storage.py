import json

import pytest

from data_persistence.storage.json_file_storage import JsonFileStorage


def test_read_all_creates_file_when_missing(tmp_path):
    file_path = tmp_path / "samples.json"
    storage = JsonFileStorage(file_path)

    result = storage.read_all()

    assert result == []
    assert file_path.exists()


def test_read_all_returns_empty_list_for_blank_file(tmp_path):
    file_path = tmp_path / "samples.json"
    file_path.write_text("   ", encoding="utf-8")
    storage = JsonFileStorage(file_path)

    assert storage.read_all() == []


def test_write_all_then_read_all_roundtrip(tmp_path):
    file_path = tmp_path / "samples.json"
    storage = JsonFileStorage(file_path)
    records = [{"id": "1", "name": "웨이퍼A"}, {"id": "2", "name": "웨이퍼B"}]

    storage.write_all(records)

    assert storage.read_all() == records


def test_write_all_preserves_korean_without_ascii_escaping(tmp_path):
    file_path = tmp_path / "samples.json"
    storage = JsonFileStorage(file_path)

    storage.write_all([{"id": "1", "customer_name": "홍길동"}])

    raw = file_path.read_text(encoding="utf-8")
    assert "홍길동" in raw


def test_write_all_does_not_leave_temp_files(tmp_path):
    file_path = tmp_path / "samples.json"
    storage = JsonFileStorage(file_path)

    storage.write_all([{"id": "1"}])

    leftovers = list(tmp_path.glob(".tmp_*"))
    assert leftovers == []


def test_read_all_raises_value_error_on_corrupted_json(tmp_path):
    file_path = tmp_path / "samples.json"
    file_path.write_text("{not valid json", encoding="utf-8")
    storage = JsonFileStorage(file_path)

    with pytest.raises(ValueError):
        storage.read_all()


def test_write_all_creates_parent_directories(tmp_path):
    file_path = tmp_path / "nested" / "dir" / "samples.json"
    storage = JsonFileStorage(file_path)

    storage.write_all([{"id": "1"}])

    assert file_path.exists()
    assert json.loads(file_path.read_text(encoding="utf-8")) == [{"id": "1"}]
