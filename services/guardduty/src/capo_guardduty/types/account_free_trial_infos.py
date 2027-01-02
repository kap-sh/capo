"""Generated from Smithy shape ``com.amazonaws.guardduty#AccountFreeTrialInfos``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.account_free_trial_info

AccountFreeTrialInfos: TypeAlias = list[
    "capo_guardduty.types.account_free_trial_info.AccountFreeTrialInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccountFreeTrialInfos:
    import capo_guardduty.types.account_free_trial_info

    out: AccountFreeTrialInfos = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.account_free_trial_info._deserialize_json(item))
    return out
