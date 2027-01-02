"""Generated from Smithy shape ``com.amazonaws.deadline#BudgetSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.budget_summary

BudgetSummaries: TypeAlias = list["capo_deadline.types.budget_summary.BudgetSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BudgetSummaries:
    import capo_deadline.types.budget_summary

    out: BudgetSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.budget_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: BudgetSummaries) -> list[Any]:
    import capo_deadline.types.budget_summary

    return [
        capo_deadline.types.budget_summary._redact_sensitive(item) for item in value
    ]
