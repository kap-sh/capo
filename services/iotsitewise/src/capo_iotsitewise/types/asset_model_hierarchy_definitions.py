"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetModelHierarchyDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_model_hierarchy_definition

AssetModelHierarchyDefinitions: TypeAlias = list[
    "capo_iotsitewise.types.asset_model_hierarchy_definition.AssetModelHierarchyDefinition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetModelHierarchyDefinitions) -> list:
    import capo_iotsitewise.types.asset_model_hierarchy_definition

    out: list = []
    for item in value:
        out.append(
            capo_iotsitewise.types.asset_model_hierarchy_definition._serialize_json(
                item
            )
        )
    return out
