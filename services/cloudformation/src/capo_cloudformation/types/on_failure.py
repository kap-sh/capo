"""Generated from Smithy shape ``com.amazonaws.cloudformation#OnFailure``."""

from typing import Literal, TypeAlias

OnFailure: TypeAlias = Literal[
    "DO_NOTHING",
    "ROLLBACK",
    "DELETE",
]


# --- awsQuery ser/de ---
def _to_query_text(value: OnFailure) -> str:
    return value


def _serialize_query(
    value: OnFailure, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
