"""Generated from Smithy shape ``com.amazonaws.redshift#DataShareStatusForProducer``."""

from typing import Literal, TypeAlias

DataShareStatusForProducer: TypeAlias = Literal[
    "ACTIVE",
    "AUTHORIZED",
    "PENDING_AUTHORIZATION",
    "DEAUTHORIZED",
    "REJECTED",
]


# --- awsQuery ser/de ---
def _to_query_text(value: DataShareStatusForProducer) -> str:
    return value


def _serialize_query(
    value: DataShareStatusForProducer, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
