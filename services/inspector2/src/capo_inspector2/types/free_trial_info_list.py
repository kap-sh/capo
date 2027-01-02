"""Generated from Smithy shape ``com.amazonaws.inspector2#FreeTrialInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.free_trial_info

FreeTrialInfoList: TypeAlias = list[
    "capo_inspector2.types.free_trial_info.FreeTrialInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FreeTrialInfoList:
    import capo_inspector2.types.free_trial_info

    out: FreeTrialInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.free_trial_info._deserialize_json(item))
    return out
