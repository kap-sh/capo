"""Generated from Smithy shape ``com.amazonaws.quicksight#LimitsProfileList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.limits_profile

LimitsProfileList: TypeAlias = list[
    "capo_quicksight.types.limits_profile.LimitsProfile"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LimitsProfileList:
    import capo_quicksight.types.limits_profile

    out: LimitsProfileList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.limits_profile._deserialize_json(item))
    return out
