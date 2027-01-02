"""Generated from Smithy shape ``com.amazonaws.deadline#BudgetActionToRemove``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.budget_action_type
    import capo_deadline.types.threshold_percentage


class BudgetActionToRemove(TypedDict, closed=True):
    type: "capo_deadline.types.budget_action_type.BudgetActionType"
    """The type of budget action to remove."""
    threshold_percentage: "capo_deadline.types.threshold_percentage.ThresholdPercentage"
    """The percentage threshold for the budget action to remove."""


# --- restJson1 ser/de ---
def _serialize_json(value: BudgetActionToRemove) -> dict:
    out: dict = {}
    import capo_deadline.types.budget_action_type

    out["type"] = capo_deadline.types.budget_action_type._serialize_json(value["type"])
    out["thresholdPercentage"] = (
        "NaN"
        if value["threshold_percentage"] != value["threshold_percentage"]
        else "Infinity"
        if value["threshold_percentage"] == float("inf")
        else "-Infinity"
        if value["threshold_percentage"] == float("-inf")
        else value["threshold_percentage"]
    )
    return out
