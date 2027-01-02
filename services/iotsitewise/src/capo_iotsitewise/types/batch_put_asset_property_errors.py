"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchPutAssetPropertyErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.batch_put_asset_property_error

BatchPutAssetPropertyErrors: TypeAlias = list[
    "capo_iotsitewise.types.batch_put_asset_property_error.BatchPutAssetPropertyError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchPutAssetPropertyErrors:
    import capo_iotsitewise.types.batch_put_asset_property_error

    out: BatchPutAssetPropertyErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.batch_put_asset_property_error._deserialize_json(
                item
            )
        )
    return out
