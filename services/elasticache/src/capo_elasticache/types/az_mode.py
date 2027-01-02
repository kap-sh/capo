"""Generated from Smithy shape ``com.amazonaws.elasticache#AZMode``."""

from typing import Literal, TypeAlias

AZMode: TypeAlias = Literal[
    "single-az",
    "cross-az",
]


# --- awsQuery ser/de ---
def _to_query_text(value: AZMode) -> str:
    return value


def _serialize_query(value: AZMode, pairs: list[tuple[str, str]], prefix: str) -> None:
    pairs.append((prefix, _to_query_text(value)))
