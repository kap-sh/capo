"""Generated from Smithy shape ``com.amazonaws.mgn#StartNetworkMigrationMappingUpdateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_job_id


class StartNetworkMigrationMappingUpdateResponse(TypedDict, closed=True):
    job_id: NotRequired["capo_mgn.types.network_migration_job_id.NetworkMigrationJobID"]
    """<p>The unique identifier of the mapping update job that was started.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartNetworkMigrationMappingUpdateResponse:
    out: StartNetworkMigrationMappingUpdateResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobID") is not None:
        out["job_id"] = data["jobID"]
    return out
