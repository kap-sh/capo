"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetCompositeModels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_composite_model

AssetCompositeModels: TypeAlias = list[
    "capo_iotsitewise.types.asset_composite_model.AssetCompositeModel"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetCompositeModels:
    import capo_iotsitewise.types.asset_composite_model

    out: AssetCompositeModels = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.asset_composite_model._deserialize_json(item))
    return out
