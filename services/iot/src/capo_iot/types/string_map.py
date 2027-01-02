"""Generated from Smithy shape ``com.amazonaws.iot#StringMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.string

StringMap: TypeAlias = dict[
    "capo_iot.types.string.String", "capo_iot.types.string.String"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StringMap:
    out: StringMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
