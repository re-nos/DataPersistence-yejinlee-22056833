# DataPersistence PoC

S-Semi 반도체 시료 생산주문관리 시스템의 데이터 영속성(Persistence) PoC입니다.
JSON 파일을 저장소로 사용하는 Repository 패턴의 CRUD 구현을 검증합니다.

## 실행 환경

- Python 3.14, `.venv` (pip 기반)

```bash
# venv 활성화 (Windows)
.venv\Scripts\activate

# 의존성 설치
pip install -r requirements.txt
```

## 테스트

```bash
pytest -q
```

## 구조

- `src/data_persistence/storage/json_file_storage.py`: JSON 파일에 대한 원자적 read/write 저수준 계층
- `src/data_persistence/models/`: `Sample`, `Order` dataclass 모델
- `src/data_persistence/repository/`: `Repository[T]` 추상 인터페이스, `JsonRepository` 공통 구현, `SampleRepository`/`OrderRepository`
- `tests/`: pytest 기반 CRUD/영속성/엣지케이스 테스트

## 설계 한계 (PoC 스코프)

- 단일 프로세스 콘솔 앱을 가정하며, 파일 잠금 등 동시성 제어는 다루지 않습니다.
- Repository는 순수 CRUD만 담당하며, 주문 상태 전이·생산 큐 계산 등 비즈니스 로직은 포함하지 않습니다.
