"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationDeployedStacksList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_deployed_stack_details

NetworkMigrationDeployedStacksList: TypeAlias = list[
    "capo_mgn.types.network_migration_deployed_stack_details.NetworkMigrationDeployedStackDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkMigrationDeployedStacksList:
    import capo_mgn.types.network_migration_deployed_stack_details

    out: NetworkMigrationDeployedStacksList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mgn.types.network_migration_deployed_stack_details._deserialize_json(
                item
            )
        )
    return out
