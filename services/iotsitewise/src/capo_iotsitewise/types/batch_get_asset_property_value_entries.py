"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchGetAssetPropertyValueEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.batch_get_asset_property_value_entry

BatchGetAssetPropertyValueEntries: TypeAlias = list[
    "capo_iotsitewise.types.batch_get_asset_property_value_entry.BatchGetAssetPropertyValueEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetAssetPropertyValueEntries) -> list:
    import capo_iotsitewise.types.batch_get_asset_property_value_entry

    out: list = []
    for item in value:
        out.append(
            capo_iotsitewise.types.batch_get_asset_property_value_entry._serialize_json(
                item
            )
        )
    return out
