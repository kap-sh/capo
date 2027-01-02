"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#TargetDatabaseEngines``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.target_database_engine

TargetDatabaseEngines: TypeAlias = list[
    "capo_migrationhubstrategy.types.target_database_engine.TargetDatabaseEngine"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TargetDatabaseEngines) -> list:
    return list(value)


def _deserialize_json(data: list) -> TargetDatabaseEngines:
    return [item for item in data if item is not None]
