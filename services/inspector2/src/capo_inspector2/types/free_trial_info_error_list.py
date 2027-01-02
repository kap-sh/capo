"""Generated from Smithy shape ``com.amazonaws.inspector2#FreeTrialInfoErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.free_trial_info_error

FreeTrialInfoErrorList: TypeAlias = list[
    "capo_inspector2.types.free_trial_info_error.FreeTrialInfoError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FreeTrialInfoErrorList:
    import capo_inspector2.types.free_trial_info_error

    out: FreeTrialInfoErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.free_trial_info_error._deserialize_json(item))
    return out
