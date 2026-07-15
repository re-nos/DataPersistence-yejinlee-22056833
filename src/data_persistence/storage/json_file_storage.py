import json
import os
import tempfile
from pathlib import Path


class JsonFileStorage:
    """단일 JSON 파일에 대한 읽기/원자적 쓰기를 담당하는 저수준 계층.

    파일 포맷: 최상위가 리스트[dict] 구조 (컬렉션 하나 = 파일 하나).
    """

    def __init__(self, file_path):
        self.file_path = Path(file_path)

    def read_all(self):
        if not self.file_path.exists():
            self._initialize_empty()
            return []
        with open(self.file_path, "r", encoding="utf-8") as f:
            content = f.read()
        if not content.strip():
            return []
        try:
            return json.loads(content)
        except json.JSONDecodeError as e:
            raise ValueError(f"손상된 JSON 파일입니다: {self.file_path} ({e})") from e

    def write_all(self, data):
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp_path = tempfile.mkstemp(
            dir=self.file_path.parent, prefix=".tmp_", suffix=".json"
        )
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp_path, self.file_path)
        except Exception:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
            raise

    def _initialize_empty(self):
        self.write_all([])
