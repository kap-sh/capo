"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetModelCompositeModelPath``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_model_composite_model_path_segment

AssetModelCompositeModelPath: TypeAlias = list[
    "capo_iotsitewise.types.asset_model_composite_model_path_segment.AssetModelCompositeModelPathSegment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetModelCompositeModelPath:
    import capo_iotsitewise.types.asset_model_composite_model_path_segment

    out: AssetModelCompositeModelPath = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.asset_model_composite_model_path_segment._deserialize_json(
                item
            )
        )
    return out
