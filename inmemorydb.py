from typing import Dict, Optional

class InMemoryDB:
    def __init__(self) -> None:
        self.committed: Dict[str, int] = {}
        self.uncommitted: Optional[Dict[str, int]] = None

    def begin_transaction(self) -> None:
        if self.uncommitted is not None:
            raise Exception("A transaction is already in progress")
        self.uncommitted = {}

    def put(self, key: str, val: int) -> None:
        if self.uncommitted is None:
            raise Exception("put() called when no transaction is in progress")
        self.uncommitted[key] = val

    def get(self, key: str) -> Optional[int]:
        if key in self.committed:
            return self.committed[key]
        return None

    def commit(self) -> None:
        if self.uncommitted is None:
            raise Exception("commit() called when no transaction is in progress")
        for key, val in self.uncommitted.items():
            self.committed[key] = val
        self.uncommitted = None

    def rollback(self) -> None:
        if self.uncommitted is None:
            raise Exception("rollback() called when no transaction is in progress")
        self.uncommitted = None
