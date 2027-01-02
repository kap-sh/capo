"""Generated from Smithy shape ``com.amazonaws.budgets#BudgetNotificationsForAccount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.budget_name
    import capo_budgets.types.notifications


class BudgetNotificationsForAccount(TypedDict, closed=True):
    notifications: NotRequired["capo_budgets.types.notifications.Notifications"]
    budget_name: NotRequired["capo_budgets.types.budget_name.BudgetName"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BudgetNotificationsForAccount:
    out: BudgetNotificationsForAccount = {}  # type: ignore[typeddict-item]
    if data.get("Notifications") is not None:
        import capo_budgets.types.notifications

        out["notifications"] = (
            capo_budgets.types.notifications._deserialize_aws_json_1_1(
                data["Notifications"]
            )
        )
    if data.get("BudgetName") is not None:
        out["budget_name"] = data["BudgetName"]
    return out
