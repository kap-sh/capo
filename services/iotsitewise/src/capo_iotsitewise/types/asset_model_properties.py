"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetModelProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_model_property

AssetModelProperties: TypeAlias = list[
    "capo_iotsitewise.types.asset_model_property.AssetModelProperty"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetModelProperties) -> list:
    import capo_iotsitewise.types.asset_model_property

    out: list = []
    for item in value:
        out.append(capo_iotsitewise.types.asset_model_property._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AssetModelProperties:
    import capo_iotsitewise.types.asset_model_property

    out: AssetModelProperties = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.asset_model_property._deserialize_json(item))
    return out
