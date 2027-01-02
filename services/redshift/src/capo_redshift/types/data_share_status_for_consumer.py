"""Generated from Smithy shape ``com.amazonaws.redshift#DataShareStatusForConsumer``."""

from typing import Literal, TypeAlias

DataShareStatusForConsumer: TypeAlias = Literal[
    "ACTIVE",
    "AVAILABLE",
]


# --- awsQuery ser/de ---
def _to_query_text(value: DataShareStatusForConsumer) -> str:
    return value


def _serialize_query(
    value: DataShareStatusForConsumer, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
