import uuid
from abc import ABC, abstractmethod
from typing import Callable, Generic, TypeVar

T = TypeVar("T")


class Repository(ABC, Generic[T]):
    @abstractmethod
    def create(self, entity: T) -> T:
        """id가 없으면 자동 생성 후 저장, 저장된 entity를 반환한다."""

    @abstractmethod
    def get(self, entity_id: str) -> T | None:
        """존재하지 않으면 None을 반환한다 (조회 실패는 정상 흐름)."""

    @abstractmethod
    def get_all(self) -> list[T]: ...

    @abstractmethod
    def update(self, entity_id: str, entity: T) -> T:
        """존재하지 않는 id면 LookupError를 발생시킨다."""

    @abstractmethod
    def delete(self, entity_id: str) -> bool:
        """성공 시 True, 대상이 없으면 False를 반환한다 (예외 없음)."""

    @abstractmethod
    def find_by(self, predicate: Callable[[T], bool]) -> list[T]:
        """predicate를 만족하는 엔티티 목록을 반환한다."""


class JsonRepository(Repository[T]):
    """JSON 파일 저장소를 사용하는 Repository 공통 구현.

    직렬화 방식(to_dict/from_dict)만 주입받아 Sample/Order 등
    서로 다른 엔티티에 재사용한다.
    """

    def __init__(self, storage, to_dict: Callable[[T], dict], from_dict: Callable[[dict], T], id_field: str = "id"):
        self._storage = storage
        self._to_dict = to_dict
        self._from_dict = from_dict
        self._id_field = id_field

    def create(self, entity: T) -> T:
        records = self._storage.read_all()
        data = self._to_dict(entity)
        if not data.get(self._id_field):
            data[self._id_field] = str(uuid.uuid4())
        records.append(data)
        self._storage.write_all(records)
        return self._from_dict(data)

    def get(self, entity_id: str) -> T | None:
        for record in self._storage.read_all():
            if record.get(self._id_field) == entity_id:
                return self._from_dict(record)
        return None

    def get_all(self) -> list[T]:
        return [self._from_dict(record) for record in self._storage.read_all()]

    def update(self, entity_id: str, entity: T) -> T:
        records = self._storage.read_all()
        for index, record in enumerate(records):
            if record.get(self._id_field) == entity_id:
                data = self._to_dict(entity)
                data[self._id_field] = entity_id
                records[index] = data
                self._storage.write_all(records)
                return self._from_dict(data)
        raise LookupError(f"id={entity_id} 대상을 찾을 수 없습니다")

    def delete(self, entity_id: str) -> bool:
        records = self._storage.read_all()
        filtered = [r for r in records if r.get(self._id_field) != entity_id]
        if len(filtered) == len(records):
            return False
        self._storage.write_all(filtered)
        return True

    def find_by(self, predicate: Callable[[T], bool]) -> list[T]:
        return [entity for entity in self.get_all() if predicate(entity)]
