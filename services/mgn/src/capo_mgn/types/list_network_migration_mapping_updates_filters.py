"""Generated from Smithy shape ``com.amazonaws.mgn#ListNetworkMigrationMappingUpdatesFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.list_network_migration_mapping_updates_i_ds_filter


class ListNetworkMigrationMappingUpdatesFilters(TypedDict, closed=True):
    job_i_ds: NotRequired[
        "capo_mgn.types.list_network_migration_mapping_updates_i_ds_filter.ListNetworkMigrationMappingUpdatesIDsFilter"
    ]
    """<p>A list of job IDs to filter by.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListNetworkMigrationMappingUpdatesFilters) -> dict:
    out: dict = {}
    if "job_i_ds" in value:
        import capo_mgn.types.list_network_migration_mapping_updates_i_ds_filter

        out["jobIDs"] = (
            capo_mgn.types.list_network_migration_mapping_updates_i_ds_filter._serialize_json(
                value["job_i_ds"]
            )
        )
    return out
