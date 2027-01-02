"""Generated from Smithy shape ``com.amazonaws.mgn#ListNetworkMigrationDeployerJobFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.list_network_migration_deployer_job_i_ds_filters


class ListNetworkMigrationDeployerJobFilters(TypedDict, closed=True):
    job_i_ds: NotRequired[
        "capo_mgn.types.list_network_migration_deployer_job_i_ds_filters.ListNetworkMigrationDeployerJobIDsFilters"
    ]
    """<p>A list of job IDs to filter by.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListNetworkMigrationDeployerJobFilters) -> dict:
    out: dict = {}
    if "job_i_ds" in value:
        import capo_mgn.types.list_network_migration_deployer_job_i_ds_filters

        out["jobIDs"] = (
            capo_mgn.types.list_network_migration_deployer_job_i_ds_filters._serialize_json(
                value["job_i_ds"]
            )
        )
    return out
