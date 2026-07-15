from dataclasses import asdict, dataclass


@dataclass
class Sample:
    name: str
    avg_production_time: float
    yield_good_count: int = 0
    yield_total_count: int = 0
    current_stock: int = 0
    id: str = ""

    @property
    def yield_rate(self) -> float:
        if self.yield_total_count == 0:
            return 0.0
        return self.yield_good_count / self.yield_total_count

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict) -> "Sample":
        return cls(
            id=data.get("id", ""),
            name=data["name"],
            avg_production_time=data["avg_production_time"],
            yield_good_count=data.get("yield_good_count", 0),
            yield_total_count=data.get("yield_total_count", 0),
            current_stock=data.get("current_stock", 0),
        )
