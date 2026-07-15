import pytest

from data_persistence.models.sample import Sample


def test_create_assigns_id_when_missing(sample_repo):
    sample = Sample(name="웨이퍼A", avg_production_time=12.0)

    created = sample_repo.create(sample)

    assert created.id != ""
    assert created.name == "웨이퍼A"


def test_create_keeps_explicit_id(sample_repo):
    sample = Sample(id="custom-id", name="웨이퍼A", avg_production_time=12.0)

    created = sample_repo.create(sample)

    assert created.id == "custom-id"


def test_get_returns_created_entity(sample_repo):
    created = sample_repo.create(Sample(name="웨이퍼A", avg_production_time=12.0))

    fetched = sample_repo.get(created.id)

    assert fetched == created


def test_get_returns_none_for_missing_id(sample_repo):
    assert sample_repo.get("no-such-id") is None


def test_get_all_returns_every_created_entity(sample_repo):
    sample_repo.create(Sample(name="웨이퍼A", avg_production_time=1.0))
    sample_repo.create(Sample(name="웨이퍼B", avg_production_time=2.0))

    all_samples = sample_repo.get_all()

    assert len(all_samples) == 2


def test_get_all_returns_empty_list_when_no_entities(sample_repo):
    assert sample_repo.get_all() == []


def test_update_modifies_existing_entity(sample_repo):
    created = sample_repo.create(Sample(name="웨이퍼A", avg_production_time=1.0, current_stock=0))

    updated = sample_repo.update(
        created.id,
        Sample(id=created.id, name="웨이퍼A", avg_production_time=1.0, current_stock=10),
    )

    assert updated.current_stock == 10
    assert sample_repo.get(created.id).current_stock == 10


def test_update_raises_lookup_error_for_missing_id(sample_repo):
    with pytest.raises(LookupError):
        sample_repo.update("no-such-id", Sample(name="웨이퍼A", avg_production_time=1.0))


def test_delete_removes_entity_and_returns_true(sample_repo):
    created = sample_repo.create(Sample(name="웨이퍼A", avg_production_time=1.0))

    result = sample_repo.delete(created.id)

    assert result is True
    assert sample_repo.get(created.id) is None


def test_delete_returns_false_for_missing_id(sample_repo):
    assert sample_repo.delete("no-such-id") is False


def test_find_by_name_filters_matching_samples(sample_repo):
    sample_repo.create(Sample(name="웨이퍼A", avg_production_time=1.0))
    sample_repo.create(Sample(name="다이오드B", avg_production_time=1.0))

    result = sample_repo.find_by_name("웨이퍼")

    assert len(result) == 1
    assert result[0].name == "웨이퍼A"
