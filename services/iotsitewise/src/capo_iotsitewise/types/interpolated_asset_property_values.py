"""Generated from Smithy shape ``com.amazonaws.iotsitewise#InterpolatedAssetPropertyValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.interpolated_asset_property_value

InterpolatedAssetPropertyValues: TypeAlias = list[
    "capo_iotsitewise.types.interpolated_asset_property_value.InterpolatedAssetPropertyValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InterpolatedAssetPropertyValues:
    import capo_iotsitewise.types.interpolated_asset_property_value

    out: InterpolatedAssetPropertyValues = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotsitewise.types.interpolated_asset_property_value._deserialize_json(
                item
            )
        )
    return out
