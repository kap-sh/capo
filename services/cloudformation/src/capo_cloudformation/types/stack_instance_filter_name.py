"""Generated from Smithy shape ``com.amazonaws.cloudformation#StackInstanceFilterName``."""

from typing import Literal, TypeAlias

StackInstanceFilterName: TypeAlias = Literal[
    "DETAILED_STATUS",
    "LAST_OPERATION_ID",
    "DRIFT_STATUS",
]


# --- awsQuery ser/de ---
def to_query_text(value: StackInstanceFilterName) -> str:
    return value


def serialize_query(
    value: StackInstanceFilterName, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
