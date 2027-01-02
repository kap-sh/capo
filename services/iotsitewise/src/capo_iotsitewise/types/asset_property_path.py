"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetPropertyPath``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_property_path_segment

AssetPropertyPath: TypeAlias = list[
    "capo_iotsitewise.types.asset_property_path_segment.AssetPropertyPathSegment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetPropertyPath:
    import capo_iotsitewise.types.asset_property_path_segment

    out: AssetPropertyPath = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.asset_property_path_segment._deserialize_json(item)
        )
    return out
