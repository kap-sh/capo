"""Generated from Smithy shape ``com.amazonaws.neptunedata#Action``."""

from typing import Literal, TypeAlias

Action: TypeAlias = Literal[
    "initiateDatabaseReset",
    "performDatabaseReset",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Action) -> str:
    return value
