"""Generated from Smithy shape ``com.amazonaws.elementalinference#DataSourceSport``."""

from typing import Literal, TypeAlias

DataSourceSport: TypeAlias = Literal[
    "basketball",
    "american-football",
    "ice-hockey",
    "soccer",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataSourceSport) -> str:
    return value
