"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetHierarchies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_hierarchy

AssetHierarchies: TypeAlias = list[
    "capo_iotsitewise.types.asset_hierarchy.AssetHierarchy"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetHierarchies:
    import capo_iotsitewise.types.asset_hierarchy

    out: AssetHierarchies = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.asset_hierarchy._deserialize_json(item))
    return out
