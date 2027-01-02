"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#HeterogeneousTargetDatabaseEngines``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.heterogeneous_target_database_engine

HeterogeneousTargetDatabaseEngines: TypeAlias = list[
    "capo_migrationhubstrategy.types.heterogeneous_target_database_engine.HeterogeneousTargetDatabaseEngine"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HeterogeneousTargetDatabaseEngines) -> list:
    return list(value)


def _deserialize_json(data: list) -> HeterogeneousTargetDatabaseEngines:
    return [item for item in data if item is not None]
