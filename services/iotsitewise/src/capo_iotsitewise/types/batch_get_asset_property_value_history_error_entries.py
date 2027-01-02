"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchGetAssetPropertyValueHistoryErrorEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.batch_get_asset_property_value_history_error_entry

BatchGetAssetPropertyValueHistoryErrorEntries: TypeAlias = list[
    "capo_iotsitewise.types.batch_get_asset_property_value_history_error_entry.BatchGetAssetPropertyValueHistoryErrorEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetAssetPropertyValueHistoryErrorEntries:
    import capo_iotsitewise.types.batch_get_asset_property_value_history_error_entry

    out: BatchGetAssetPropertyValueHistoryErrorEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.batch_get_asset_property_value_history_error_entry._deserialize_json(
                item
            )
        )
    return out
