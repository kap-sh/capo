"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchGetAssetPropertyValueHistorySuccessEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.batch_get_asset_property_value_history_success_entry

BatchGetAssetPropertyValueHistorySuccessEntries: TypeAlias = list[
    "capo_iotsitewise.types.batch_get_asset_property_value_history_success_entry.BatchGetAssetPropertyValueHistorySuccessEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetAssetPropertyValueHistorySuccessEntries:
    import capo_iotsitewise.types.batch_get_asset_property_value_history_success_entry

    out: BatchGetAssetPropertyValueHistorySuccessEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.batch_get_asset_property_value_history_success_entry._deserialize_json(
                item
            )
        )
    return out
