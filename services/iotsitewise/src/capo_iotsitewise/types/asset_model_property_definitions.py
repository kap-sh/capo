"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetModelPropertyDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_model_property_definition

AssetModelPropertyDefinitions: TypeAlias = list[
    "capo_iotsitewise.types.asset_model_property_definition.AssetModelPropertyDefinition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetModelPropertyDefinitions) -> list:
    import capo_iotsitewise.types.asset_model_property_definition

    out: list = []
    for item in value:
        out.append(
            capo_iotsitewise.types.asset_model_property_definition._serialize_json(item)
        )
    return out
