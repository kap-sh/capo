"""Generated from Smithy shape ``com.amazonaws.mgn#ListNetworkMigrationCodeGenerationSegmentsFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.list_network_migration_code_generation_segments_i_ds_filter


class ListNetworkMigrationCodeGenerationSegmentsFilters(TypedDict, closed=True):
    segment_i_ds: NotRequired[
        "capo_mgn.types.list_network_migration_code_generation_segments_i_ds_filter.ListNetworkMigrationCodeGenerationSegmentsIDsFilter"
    ]
    """<p>A list of segment IDs to filter by.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListNetworkMigrationCodeGenerationSegmentsFilters) -> dict:
    out: dict = {}
    if "segment_i_ds" in value:
        import capo_mgn.types.list_network_migration_code_generation_segments_i_ds_filter

        out["segmentIDs"] = (
            capo_mgn.types.list_network_migration_code_generation_segments_i_ds_filter._serialize_json(
                value["segment_i_ds"]
            )
        )
    return out
