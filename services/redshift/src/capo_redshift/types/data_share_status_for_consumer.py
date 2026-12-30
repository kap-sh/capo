"""Generated from Smithy shape ``com.amazonaws.redshift#DataShareStatusForConsumer``."""

from typing import Literal, TypeAlias

DataShareStatusForConsumer: TypeAlias = Literal[
    "ACTIVE",
    "AVAILABLE",
]


# --- awsQuery ser/de ---
def to_query_text(value: DataShareStatusForConsumer) -> str:
    return value


def serialize_query(
    value: DataShareStatusForConsumer, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
