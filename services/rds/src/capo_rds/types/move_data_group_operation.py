"""Generated from Smithy shape ``com.amazonaws.rds#MoveDataGroupOperation``."""

from typing import Literal, TypeAlias

MoveDataGroupOperation: TypeAlias = Literal[
    "prepare-move",
    "execute-move",
    "cancel-move",
]


# --- awsQuery ser/de ---
def to_query_text(value: MoveDataGroupOperation) -> str:
    return value


def serialize_query(
    value: MoveDataGroupOperation, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
