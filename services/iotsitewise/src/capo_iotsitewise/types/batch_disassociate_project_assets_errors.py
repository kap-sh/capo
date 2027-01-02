"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchDisassociateProjectAssetsErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_error_details

BatchDisassociateProjectAssetsErrors: TypeAlias = list[
    "capo_iotsitewise.types.asset_error_details.AssetErrorDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchDisassociateProjectAssetsErrors:
    import capo_iotsitewise.types.asset_error_details

    out: BatchDisassociateProjectAssetsErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.asset_error_details._deserialize_json(item))
    return out
