"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetPropertyValueHistory``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_property_value

AssetPropertyValueHistory: TypeAlias = list[
    "capo_iotsitewise.types.asset_property_value.AssetPropertyValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetPropertyValueHistory:
    import capo_iotsitewise.types.asset_property_value

    out: AssetPropertyValueHistory = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.asset_property_value._deserialize_json(item))
    return out
