"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchGetAssetPropertyAggregatesSkippedEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.batch_get_asset_property_aggregates_skipped_entry

BatchGetAssetPropertyAggregatesSkippedEntries: TypeAlias = list[
    "capo_iotsitewise.types.batch_get_asset_property_aggregates_skipped_entry.BatchGetAssetPropertyAggregatesSkippedEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetAssetPropertyAggregatesSkippedEntries:
    import capo_iotsitewise.types.batch_get_asset_property_aggregates_skipped_entry

    out: BatchGetAssetPropertyAggregatesSkippedEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.batch_get_asset_property_aggregates_skipped_entry._deserialize_json(
                item
            )
        )
    return out
