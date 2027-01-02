"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetPropertyValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_property_value

AssetPropertyValues: TypeAlias = list[
    "capo_iotsitewise.types.asset_property_value.AssetPropertyValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssetPropertyValues) -> list:
    import capo_iotsitewise.types.asset_property_value

    out: list = []
    for item in value:
        out.append(capo_iotsitewise.types.asset_property_value._serialize_json(item))
    return out
