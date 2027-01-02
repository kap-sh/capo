"""Generated from Smithy shape ``com.amazonaws.guardduty#AccountSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.account_summary

AccountSummaries: TypeAlias = list[
    "capo_guardduty.types.account_summary.AccountSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccountSummaries:
    import capo_guardduty.types.account_summary

    out: AccountSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.account_summary._deserialize_json(item))
    return out
