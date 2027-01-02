"""Generated from Smithy shape ``com.amazonaws.mgn#ListNetworkMigrationAnalysesFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.list_network_migration_analyses_i_ds_filter


class ListNetworkMigrationAnalysesFilters(TypedDict, closed=True):
    job_i_ds: NotRequired[
        "capo_mgn.types.list_network_migration_analyses_i_ds_filter.ListNetworkMigrationAnalysesIDsFilter"
    ]
    """<p>A list of job IDs to filter by.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListNetworkMigrationAnalysesFilters) -> dict:
    out: dict = {}
    if "job_i_ds" in value:
        import capo_mgn.types.list_network_migration_analyses_i_ds_filter

        out["jobIDs"] = (
            capo_mgn.types.list_network_migration_analyses_i_ds_filter._serialize_json(
                value["job_i_ds"]
            )
        )
    return out
