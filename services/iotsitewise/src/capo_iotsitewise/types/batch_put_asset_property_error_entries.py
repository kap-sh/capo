"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchPutAssetPropertyErrorEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.batch_put_asset_property_error_entry

BatchPutAssetPropertyErrorEntries: TypeAlias = list[
    "capo_iotsitewise.types.batch_put_asset_property_error_entry.BatchPutAssetPropertyErrorEntry"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> BatchPutAssetPropertyErrorEntries:
    import capo_iotsitewise.types.batch_put_asset_property_error_entry

    out: BatchPutAssetPropertyErrorEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.batch_put_asset_property_error_entry.deserialize_json(
                item
            )
        )
    return out
