"""Generated from Smithy shape ``com.amazonaws.mgn#StartNetworkMigrationDeployerJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_job_id


class StartNetworkMigrationDeployerJobResponse(TypedDict, closed=True):
    job_id: NotRequired["capo_mgn.types.network_migration_job_id.NetworkMigrationJobID"]
    """<p>The unique identifier of the deployer job that was started.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartNetworkMigrationDeployerJobResponse:
    out: StartNetworkMigrationDeployerJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobID") is not None:
        out["job_id"] = data["jobID"]
    return out
