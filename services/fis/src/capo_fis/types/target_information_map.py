"""Generated from Smithy shape ``com.amazonaws.fis#TargetInformationMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.target_information_key
    import capo_fis.types.target_information_value

TargetInformationMap: TypeAlias = dict[
    "capo_fis.types.target_information_key.TargetInformationKey",
    "capo_fis.types.target_information_value.TargetInformationValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TargetInformationMap:
    out: TargetInformationMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
