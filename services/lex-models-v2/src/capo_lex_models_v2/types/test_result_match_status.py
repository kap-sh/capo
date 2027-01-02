"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#TestResultMatchStatus``."""

from typing import Literal, TypeAlias, cast

TestResultMatchStatus: TypeAlias = Literal[
    "Matched",
    "Mismatched",
    "ExecutionError",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TestResultMatchStatus) -> str:
    return value


def _deserialize_json(data: str) -> TestResultMatchStatus:
    return cast(TestResultMatchStatus, data)
