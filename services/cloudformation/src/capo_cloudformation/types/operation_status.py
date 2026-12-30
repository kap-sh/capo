"""Generated from Smithy shape ``com.amazonaws.cloudformation#OperationStatus``."""

from typing import Literal, TypeAlias

OperationStatus: TypeAlias = Literal[
    "PENDING",
    "IN_PROGRESS",
    "SUCCESS",
    "FAILED",
]


# --- awsQuery ser/de ---
def to_query_text(value: OperationStatus) -> str:
    return value


def serialize_query(
    value: OperationStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
