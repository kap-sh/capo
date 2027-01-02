"""Generated from Smithy shape ``com.amazonaws.greengrassv2#StringMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.non_empty_string

StringMap: TypeAlias = dict[
    "capo_greengrassv2.types.non_empty_string.NonEmptyString",
    "capo_greengrassv2.types.non_empty_string.NonEmptyString",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StringMap:
    out: StringMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
