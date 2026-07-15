from data_persistence.models.sample import Sample


def test_to_dict_from_dict_roundtrip():
    sample = Sample(
        id="s1",
        name="웨이퍼A",
        avg_production_time=12.5,
        yield_good_count=90,
        yield_total_count=100,
        current_stock=5,
    )

    restored = Sample.from_dict(sample.to_dict())

    assert restored == sample


def test_yield_rate_computes_ratio():
    sample = Sample(name="웨이퍼A", avg_production_time=1.0, yield_good_count=3, yield_total_count=4)

    assert sample.yield_rate == 0.75


def test_yield_rate_defends_against_zero_denominator():
    sample = Sample(name="웨이퍼A", avg_production_time=1.0)

    assert sample.yield_rate == 0.0


def test_from_dict_defaults_optional_fields():
    restored = Sample.from_dict({"name": "웨이퍼B", "avg_production_time": 3.0})

    assert restored.id == ""
    assert restored.yield_good_count == 0
    assert restored.yield_total_count == 0
    assert restored.current_stock == 0
