"""Generated from Smithy shape ``com.amazonaws.greengrassv2#ComponentVersionRequirementMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.non_empty_string

ComponentVersionRequirementMap: TypeAlias = dict[
    "capo_greengrassv2.types.non_empty_string.NonEmptyString",
    "capo_greengrassv2.types.non_empty_string.NonEmptyString",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ComponentVersionRequirementMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
