"""Generated from Smithy shape ``com.amazonaws.guardduty#UsageTopAccountsResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.usage_top_accounts_result

UsageTopAccountsResultList: TypeAlias = list[
    "capo_guardduty.types.usage_top_accounts_result.UsageTopAccountsResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UsageTopAccountsResultList:
    import capo_guardduty.types.usage_top_accounts_result

    out: UsageTopAccountsResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_guardduty.types.usage_top_accounts_result._deserialize_json(item)
        )
    return out
