"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetModelCompositeModelDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_model_composite_model_definition

AssetModelCompositeModelDefinitions: TypeAlias = list[
    "capo_iotsitewise.types.asset_model_composite_model_definition.AssetModelCompositeModelDefinition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetModelCompositeModelDefinitions) -> list:
    import capo_iotsitewise.types.asset_model_composite_model_definition

    out: list = []
    for item in value:
        out.append(
            capo_iotsitewise.types.asset_model_composite_model_definition._serialize_json(
                item
            )
        )
    return out
