"""Generated from Smithy shape ``com.amazonaws.mgn#ListNetworkMigrationDefinitionsRequestFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_defintions_i_ds_filter


class ListNetworkMigrationDefinitionsRequestFilters(TypedDict, closed=True):
    network_migration_definition_i_ds: NotRequired[
        "capo_mgn.types.network_migration_defintions_i_ds_filter.NetworkMigrationDefintionsIDsFilter"
    ]
    """<p>A list of definition IDs to filter by.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListNetworkMigrationDefinitionsRequestFilters) -> dict:
    out: dict = {}
    if "network_migration_definition_i_ds" in value:
        import capo_mgn.types.network_migration_defintions_i_ds_filter

        out["networkMigrationDefinitionIDs"] = (
            capo_mgn.types.network_migration_defintions_i_ds_filter._serialize_json(
                value["network_migration_definition_i_ds"]
            )
        )
    return out
