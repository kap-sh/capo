"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetModelCompositeModels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_model_composite_model

AssetModelCompositeModels: TypeAlias = list[
    "capo_iotsitewise.types.asset_model_composite_model.AssetModelCompositeModel"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetModelCompositeModels) -> list:
    import capo_iotsitewise.types.asset_model_composite_model

    out: list = []
    for item in value:
        out.append(
            capo_iotsitewise.types.asset_model_composite_model._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> AssetModelCompositeModels:
    import capo_iotsitewise.types.asset_model_composite_model

    out: AssetModelCompositeModels = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.asset_model_composite_model._deserialize_json(item)
        )
    return out
