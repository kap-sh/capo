"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchGetAssetPropertyAggregatesErrorEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.batch_get_asset_property_aggregates_error_entry

BatchGetAssetPropertyAggregatesErrorEntries: TypeAlias = list[
    "capo_iotsitewise.types.batch_get_asset_property_aggregates_error_entry.BatchGetAssetPropertyAggregatesErrorEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetAssetPropertyAggregatesErrorEntries:
    import capo_iotsitewise.types.batch_get_asset_property_aggregates_error_entry

    out: BatchGetAssetPropertyAggregatesErrorEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.batch_get_asset_property_aggregates_error_entry._deserialize_json(
                item
            )
        )
    return out
