"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#AssetsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.asset_value

AssetsMap: TypeAlias = dict[
    "str", "capo_sagemaker_geospatial.types.asset_value.AssetValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssetsMap:
    out: AssetsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_sagemaker_geospatial.types.asset_value

        out[key] = capo_sagemaker_geospatial.types.asset_value._deserialize_json(value)
    return out
