"""Generated from Smithy shape ``com.amazonaws.cleanrooms#PrivacyBudgetTemplateSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.privacy_budget_template_summary

PrivacyBudgetTemplateSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.privacy_budget_template_summary.PrivacyBudgetTemplateSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PrivacyBudgetTemplateSummaryList:
    import capo_cleanrooms.types.privacy_budget_template_summary

    out: PrivacyBudgetTemplateSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.privacy_budget_template_summary._deserialize_json(
                item
            )
        )
    return out
