"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchGetAssetPropertyAggregatesEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.batch_get_asset_property_aggregates_entry

BatchGetAssetPropertyAggregatesEntries: TypeAlias = list[
    "capo_iotsitewise.types.batch_get_asset_property_aggregates_entry.BatchGetAssetPropertyAggregatesEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetAssetPropertyAggregatesEntries) -> list:
    import capo_iotsitewise.types.batch_get_asset_property_aggregates_entry

    out: list = []
    for item in value:
        out.append(
            capo_iotsitewise.types.batch_get_asset_property_aggregates_entry._serialize_json(
                item
            )
        )
    return out
