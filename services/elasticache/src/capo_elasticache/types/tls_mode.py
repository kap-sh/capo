"""Generated from Smithy shape ``com.amazonaws.elasticache#TlsMode``."""

from typing import Literal, TypeAlias

TlsMode: TypeAlias = Literal[
    "none",
    "verify-ca",
]


# --- awsQuery ser/de ---
def _to_query_text(value: TlsMode) -> str:
    return value


def _serialize_query(value: TlsMode, pairs: list[tuple[str, str]], prefix: str) -> None:
    pairs.append((prefix, _to_query_text(value)))
