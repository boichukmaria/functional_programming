from functools import total_ordering
from types import NotImplementedType


@total_ordering
class StudentRank:
    def __init__(
        self,
        name: str,
        age: int,
        group: str,
        score: float,
    ) -> None:
        self.name = name
        self.age = age
        self.group = group
        self.score = score

    def __repr__(self) -> str:
        return (
            f"StudentRank(name={self.name!r}, age={self.age}, "
            f"group={self.group!r}, score={self.score})"
        )

    def _comparison_key(self) -> tuple[float, str]:
        return self.score, self.name

    def __eq__(self, other: object) -> bool | NotImplementedType:
        if not isinstance(other, StudentRank):
            return NotImplemented

        return self._comparison_key() == other._comparison_key()

    def __lt__(self, other: object) -> bool | NotImplementedType:
        if not isinstance(other, StudentRank):
            return NotImplemented

        return self._comparison_key() < other._comparison_key()
