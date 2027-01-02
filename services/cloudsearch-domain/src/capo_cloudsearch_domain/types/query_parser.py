"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#QueryParser``."""

from typing import Literal, TypeAlias

QueryParser: TypeAlias = Literal[
    "simple",
    "structured",
    "lucene",
    "dismax",
]


# --- restJson1 ser/de ---
def _serialize_json(value: QueryParser) -> str:
    return value
