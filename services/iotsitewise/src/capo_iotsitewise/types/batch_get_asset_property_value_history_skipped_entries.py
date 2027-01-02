"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchGetAssetPropertyValueHistorySkippedEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.batch_get_asset_property_value_history_skipped_entry

BatchGetAssetPropertyValueHistorySkippedEntries: TypeAlias = list[
    "capo_iotsitewise.types.batch_get_asset_property_value_history_skipped_entry.BatchGetAssetPropertyValueHistorySkippedEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetAssetPropertyValueHistorySkippedEntries:
    import capo_iotsitewise.types.batch_get_asset_property_value_history_skipped_entry

    out: BatchGetAssetPropertyValueHistorySkippedEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.batch_get_asset_property_value_history_skipped_entry._deserialize_json(
                item
            )
        )
    return out
