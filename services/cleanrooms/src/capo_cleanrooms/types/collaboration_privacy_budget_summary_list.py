"""Generated from Smithy shape ``com.amazonaws.cleanrooms#CollaborationPrivacyBudgetSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.collaboration_privacy_budget_summary

CollaborationPrivacyBudgetSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.collaboration_privacy_budget_summary.CollaborationPrivacyBudgetSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CollaborationPrivacyBudgetSummaryList:
    import capo_cleanrooms.types.collaboration_privacy_budget_summary

    out: CollaborationPrivacyBudgetSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.collaboration_privacy_budget_summary._deserialize_json(
                item
            )
        )
    return out
