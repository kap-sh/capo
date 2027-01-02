"""Generated from Smithy shape ``com.amazonaws.redshift#ReservedNodeExchangeActionType``."""

from typing import Literal, TypeAlias

ReservedNodeExchangeActionType: TypeAlias = Literal[
    "restore-cluster",
    "resize-cluster",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ReservedNodeExchangeActionType) -> str:
    return value


def _serialize_query(
    value: ReservedNodeExchangeActionType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
