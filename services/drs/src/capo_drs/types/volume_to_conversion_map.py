"""Generated from Smithy shape ``com.amazonaws.drs#VolumeToConversionMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.conversion_map
    import capo_drs.types.large_bounded_string

VolumeToConversionMap: TypeAlias = dict[
    "capo_drs.types.large_bounded_string.LargeBoundedString",
    "capo_drs.types.conversion_map.ConversionMap",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VolumeToConversionMap:
    out: VolumeToConversionMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_drs.types.conversion_map

        out[key] = capo_drs.types.conversion_map._deserialize_json(value)
    return out
