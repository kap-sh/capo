"""Generated from Smithy shape ``com.amazonaws.s3tables#MigrationRequestedState``."""

from typing import Literal, TypeAlias

MigrationRequestedState: TypeAlias = Literal[
    "queued",
    "cancelled",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MigrationRequestedState) -> str:
    return value
