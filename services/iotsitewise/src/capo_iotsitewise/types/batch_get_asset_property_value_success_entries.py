"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchGetAssetPropertyValueSuccessEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.batch_get_asset_property_value_success_entry

BatchGetAssetPropertyValueSuccessEntries: TypeAlias = list[
    "capo_iotsitewise.types.batch_get_asset_property_value_success_entry.BatchGetAssetPropertyValueSuccessEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetAssetPropertyValueSuccessEntries:
    import capo_iotsitewise.types.batch_get_asset_property_value_success_entry

    out: BatchGetAssetPropertyValueSuccessEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.batch_get_asset_property_value_success_entry._deserialize_json(
                item
            )
        )
    return out
