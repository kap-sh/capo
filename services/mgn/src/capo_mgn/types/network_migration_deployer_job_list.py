"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationDeployerJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_deployer_job_details

NetworkMigrationDeployerJobList: TypeAlias = list[
    "capo_mgn.types.network_migration_deployer_job_details.NetworkMigrationDeployerJobDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> NetworkMigrationDeployerJobList:
    import capo_mgn.types.network_migration_deployer_job_details

    out: NetworkMigrationDeployerJobList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mgn.types.network_migration_deployer_job_details._deserialize_json(
                item
            )
        )
    return out
