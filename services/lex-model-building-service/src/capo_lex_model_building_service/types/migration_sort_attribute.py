"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#MigrationSortAttribute``."""

from typing import Literal, TypeAlias

MigrationSortAttribute: TypeAlias = Literal[
    "V1_BOT_NAME",
    "MIGRATION_DATE_TIME",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MigrationSortAttribute) -> str:
    return value
