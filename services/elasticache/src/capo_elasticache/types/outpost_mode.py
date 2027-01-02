"""Generated from Smithy shape ``com.amazonaws.elasticache#OutpostMode``."""

from typing import Literal, TypeAlias

OutpostMode: TypeAlias = Literal[
    "single-outpost",
    "cross-outpost",
]


# --- awsQuery ser/de ---
def _to_query_text(value: OutpostMode) -> str:
    return value


def _serialize_query(
    value: OutpostMode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
