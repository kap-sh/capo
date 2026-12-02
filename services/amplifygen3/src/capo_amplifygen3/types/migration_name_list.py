"""Generated from Smithy shape ``com.amazonaws.amplifygen3#MigrationNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.migration_name

MigrationNameList: TypeAlias = list[
    "capo_amplifygen3.types.migration_name.MigrationName"
]


# --- restJson1 ser/de ---
def serialize_json(value: MigrationNameList) -> list:
    return list(value)


def deserialize_json(data: list) -> MigrationNameList:
    return [item for item in data if item is not None]
