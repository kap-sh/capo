"""Generated from Smithy shape ``com.amazonaws.sustainability#DimensionsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sustainability.types.dimension
    import capo_sustainability.types.dimension_value

DimensionsMap: TypeAlias = dict[
    "capo_sustainability.types.dimension.Dimension",
    "capo_sustainability.types.dimension_value.DimensionValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DimensionsMap:
    out: DimensionsMap = {}
    for key, value in data.items():
        import capo_sustainability.types.dimension

        if value is None:
            continue
        out[capo_sustainability.types.dimension._deserialize_json(key)] = value
    return out
