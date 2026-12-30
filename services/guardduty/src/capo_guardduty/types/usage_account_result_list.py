"""Generated from Smithy shape ``com.amazonaws.guardduty#UsageAccountResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.usage_account_result

UsageAccountResultList: TypeAlias = list[
    "capo_guardduty.types.usage_account_result.UsageAccountResult"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> UsageAccountResultList:
    import capo_guardduty.types.usage_account_result

    out: UsageAccountResultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.usage_account_result.deserialize_json(item))
    return out
