"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#HomogeneousTargetDatabaseEngines``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.homogeneous_target_database_engine

HomogeneousTargetDatabaseEngines: TypeAlias = list[
    "capo_migrationhubstrategy.types.homogeneous_target_database_engine.HomogeneousTargetDatabaseEngine"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HomogeneousTargetDatabaseEngines) -> list:
    return list(value)


def _deserialize_json(data: list) -> HomogeneousTargetDatabaseEngines:
    return [item for item in data if item is not None]
