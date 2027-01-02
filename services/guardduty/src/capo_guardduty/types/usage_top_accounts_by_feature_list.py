"""Generated from Smithy shape ``com.amazonaws.guardduty#UsageTopAccountsByFeatureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.usage_top_account_result

UsageTopAccountsByFeatureList: TypeAlias = list[
    "capo_guardduty.types.usage_top_account_result.UsageTopAccountResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UsageTopAccountsByFeatureList:
    import capo_guardduty.types.usage_top_account_result

    out: UsageTopAccountsByFeatureList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_guardduty.types.usage_top_account_result._deserialize_json(item)
        )
    return out
