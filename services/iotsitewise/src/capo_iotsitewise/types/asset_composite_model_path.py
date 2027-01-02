"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetCompositeModelPath``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_composite_model_path_segment

AssetCompositeModelPath: TypeAlias = list[
    "capo_iotsitewise.types.asset_composite_model_path_segment.AssetCompositeModelPathSegment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetCompositeModelPath:
    import capo_iotsitewise.types.asset_composite_model_path_segment

    out: AssetCompositeModelPath = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.asset_composite_model_path_segment._deserialize_json(
                item
            )
        )
    return out
