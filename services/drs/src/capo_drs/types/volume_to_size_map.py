"""Generated from Smithy shape ``com.amazonaws.drs#VolumeToSizeMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.large_bounded_string
    import capo_drs.types.positive_integer

VolumeToSizeMap: TypeAlias = dict[
    "capo_drs.types.large_bounded_string.LargeBoundedString",
    "capo_drs.types.positive_integer.PositiveInteger",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VolumeToSizeMap:
    out: VolumeToSizeMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
