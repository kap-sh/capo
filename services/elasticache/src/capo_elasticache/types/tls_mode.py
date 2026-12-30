"""Generated from Smithy shape ``com.amazonaws.elasticache#TlsMode``."""

from typing import Literal, TypeAlias

TlsMode: TypeAlias = Literal[
    "none",
    "verify-ca",
]


# --- awsQuery ser/de ---
def to_query_text(value: TlsMode) -> str:
    return value


def serialize_query(value: TlsMode, pairs: list[tuple[str, str]], prefix: str) -> None:
    pairs.append((prefix, to_query_text(value)))
