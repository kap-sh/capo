"""Generated from Smithy shape ``com.amazonaws.cleanrooms#PrivacyBudgetSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.privacy_budget_summary

PrivacyBudgetSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.privacy_budget_summary.PrivacyBudgetSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PrivacyBudgetSummaryList:
    import capo_cleanrooms.types.privacy_budget_summary

    out: PrivacyBudgetSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.privacy_budget_summary._deserialize_json(item))
    return out
