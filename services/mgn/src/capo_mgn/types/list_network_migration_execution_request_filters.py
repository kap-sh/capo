"""Generated from Smithy shape ``com.amazonaws.mgn#ListNetworkMigrationExecutionRequestFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_execution_i_ds_filter
    import capo_mgn.types.network_migration_execution_statuses_filter


class ListNetworkMigrationExecutionRequestFilters(TypedDict, closed=True):
    network_migration_execution_i_ds: NotRequired[
        "capo_mgn.types.network_migration_execution_i_ds_filter.NetworkMigrationExecutionIDsFilter"
    ]
    """<p>A list of execution IDs to filter by.</p>"""
    network_migration_execution_statuses: NotRequired[
        "capo_mgn.types.network_migration_execution_statuses_filter.NetworkMigrationExecutionStatusesFilter"
    ]
    """<p>A list of execution statuses to filter by.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListNetworkMigrationExecutionRequestFilters) -> dict:
    out: dict = {}
    if "network_migration_execution_i_ds" in value:
        import capo_mgn.types.network_migration_execution_i_ds_filter

        out["networkMigrationExecutionIDs"] = (
            capo_mgn.types.network_migration_execution_i_ds_filter._serialize_json(
                value["network_migration_execution_i_ds"]
            )
        )
    if "network_migration_execution_statuses" in value:
        import capo_mgn.types.network_migration_execution_statuses_filter

        out["networkMigrationExecutionStatuses"] = (
            capo_mgn.types.network_migration_execution_statuses_filter._serialize_json(
                value["network_migration_execution_statuses"]
            )
        )
    return out
