from data_persistence.models.sample import Sample
from data_persistence.repository.base import JsonRepository


class SampleRepository(JsonRepository[Sample]):
    def __init__(self, storage):
        super().__init__(storage, to_dict=Sample.to_dict, from_dict=Sample.from_dict)

    def find_by_name(self, keyword: str) -> list[Sample]:
        return self.find_by(lambda sample: keyword in sample.name)
