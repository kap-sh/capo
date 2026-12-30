"""Generated from Smithy shape ``com.amazonaws.elasticache#OutpostMode``."""

from typing import Literal, TypeAlias

OutpostMode: TypeAlias = Literal[
    "single-outpost",
    "cross-outpost",
]


# --- awsQuery ser/de ---
def to_query_text(value: OutpostMode) -> str:
    return value


def serialize_query(
    value: OutpostMode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
