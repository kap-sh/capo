"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_property

AssetProperties: TypeAlias = list["capo_iotsitewise.types.asset_property.AssetProperty"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetProperties:
    import capo_iotsitewise.types.asset_property

    out: AssetProperties = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.asset_property._deserialize_json(item))
    return out
