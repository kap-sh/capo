"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchAssociateProjectAssetsErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_error_details

BatchAssociateProjectAssetsErrors: TypeAlias = list[
    "capo_iotsitewise.types.asset_error_details.AssetErrorDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchAssociateProjectAssetsErrors:
    import capo_iotsitewise.types.asset_error_details

    out: BatchAssociateProjectAssetsErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.asset_error_details._deserialize_json(item))
    return out
