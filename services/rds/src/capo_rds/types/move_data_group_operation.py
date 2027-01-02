"""Generated from Smithy shape ``com.amazonaws.rds#MoveDataGroupOperation``."""

from typing import Literal, TypeAlias

MoveDataGroupOperation: TypeAlias = Literal[
    "prepare-move",
    "execute-move",
    "cancel-move",
]


# --- awsQuery ser/de ---
def _to_query_text(value: MoveDataGroupOperation) -> str:
    return value


def _serialize_query(
    value: MoveDataGroupOperation, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
