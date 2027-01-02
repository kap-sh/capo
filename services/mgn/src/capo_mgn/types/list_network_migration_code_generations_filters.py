"""Generated from Smithy shape ``com.amazonaws.mgn#ListNetworkMigrationCodeGenerationsFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.list_network_migration_code_generations_i_ds_filter


class ListNetworkMigrationCodeGenerationsFilters(TypedDict, closed=True):
    job_i_ds: NotRequired[
        "capo_mgn.types.list_network_migration_code_generations_i_ds_filter.ListNetworkMigrationCodeGenerationsIDsFilter"
    ]
    """<p>A list of job IDs to filter by.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListNetworkMigrationCodeGenerationsFilters) -> dict:
    out: dict = {}
    if "job_i_ds" in value:
        import capo_mgn.types.list_network_migration_code_generations_i_ds_filter

        out["jobIDs"] = (
            capo_mgn.types.list_network_migration_code_generations_i_ds_filter._serialize_json(
                value["job_i_ds"]
            )
        )
    return out
