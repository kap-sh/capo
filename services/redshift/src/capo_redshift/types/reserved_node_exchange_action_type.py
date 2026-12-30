"""Generated from Smithy shape ``com.amazonaws.redshift#ReservedNodeExchangeActionType``."""

from typing import Literal, TypeAlias

ReservedNodeExchangeActionType: TypeAlias = Literal[
    "restore-cluster",
    "resize-cluster",
]


# --- awsQuery ser/de ---
def to_query_text(value: ReservedNodeExchangeActionType) -> str:
    return value


def serialize_query(
    value: ReservedNodeExchangeActionType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
