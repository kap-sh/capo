"""Generated from Smithy shape ``com.amazonaws.redshift#ActionType``."""

from typing import Literal, TypeAlias

ActionType: TypeAlias = Literal[
    "restore-cluster",
    "recommend-node-config",
    "resize-cluster",
]


# --- awsQuery ser/de ---
def to_query_text(value: ActionType) -> str:
    return value


def serialize_query(
    value: ActionType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
