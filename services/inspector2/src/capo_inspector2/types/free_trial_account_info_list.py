"""Generated from Smithy shape ``com.amazonaws.inspector2#FreeTrialAccountInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.free_trial_account_info

FreeTrialAccountInfoList: TypeAlias = list[
    "capo_inspector2.types.free_trial_account_info.FreeTrialAccountInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FreeTrialAccountInfoList:
    import capo_inspector2.types.free_trial_account_info

    out: FreeTrialAccountInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector2.types.free_trial_account_info._deserialize_json(item)
        )
    return out
