"""Generated from Smithy shape ``com.amazonaws.neptunedata#Format``."""

from typing import Literal, TypeAlias

Format: TypeAlias = Literal[
    "csv",
    "opencypher",
    "ntriples",
    "nquads",
    "rdfxml",
    "turtle",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Format) -> str:
    return value
