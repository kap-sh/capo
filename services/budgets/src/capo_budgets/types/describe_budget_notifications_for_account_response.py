"""Generated from Smithy shape ``com.amazonaws.budgets#DescribeBudgetNotificationsForAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.budget_notifications_for_account_list
    import capo_budgets.types.generic_string


class DescribeBudgetNotificationsForAccountResponse(TypedDict, closed=True):
    budget_notifications_for_account: NotRequired[
        "capo_budgets.types.budget_notifications_for_account_list.BudgetNotificationsForAccountList"
    ]
    """<p> A list of budget names and associated notifications for an account. </p>"""
    next_token: NotRequired["capo_budgets.types.generic_string.GenericString"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeBudgetNotificationsForAccountResponse:
    out: DescribeBudgetNotificationsForAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("BudgetNotificationsForAccount") is not None:
        import capo_budgets.types.budget_notifications_for_account_list

        out["budget_notifications_for_account"] = (
            capo_budgets.types.budget_notifications_for_account_list._deserialize_aws_json_1_1(
                data["BudgetNotificationsForAccount"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
