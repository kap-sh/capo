"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchGetAssetPropertyValueErrorEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.batch_get_asset_property_value_error_entry

BatchGetAssetPropertyValueErrorEntries: TypeAlias = list[
    "capo_iotsitewise.types.batch_get_asset_property_value_error_entry.BatchGetAssetPropertyValueErrorEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetAssetPropertyValueErrorEntries:
    import capo_iotsitewise.types.batch_get_asset_property_value_error_entry

    out: BatchGetAssetPropertyValueErrorEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.batch_get_asset_property_value_error_entry._deserialize_json(
                item
            )
        )
    return out
