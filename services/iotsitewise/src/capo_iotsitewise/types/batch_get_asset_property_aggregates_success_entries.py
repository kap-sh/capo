"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchGetAssetPropertyAggregatesSuccessEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.batch_get_asset_property_aggregates_success_entry

BatchGetAssetPropertyAggregatesSuccessEntries: TypeAlias = list[
    "capo_iotsitewise.types.batch_get_asset_property_aggregates_success_entry.BatchGetAssetPropertyAggregatesSuccessEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetAssetPropertyAggregatesSuccessEntries:
    import capo_iotsitewise.types.batch_get_asset_property_aggregates_success_entry

    out: BatchGetAssetPropertyAggregatesSuccessEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.batch_get_asset_property_aggregates_success_entry._deserialize_json(
                item
            )
        )
    return out
