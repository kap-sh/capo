"""Generated from Smithy shape ``com.amazonaws.budgets#CreateNotificationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.account_id
    import capo_budgets.types.budget_name
    import capo_budgets.types.notification
    import capo_budgets.types.subscribers


class CreateNotificationRequest(TypedDict, closed=True):
    account_id: "capo_budgets.types.account_id.AccountId"
    """<p>The <code>accountId</code> that is associated with the budget that you want to create a notification for.</p>"""
    budget_name: "capo_budgets.types.budget_name.BudgetName"
    """<p>The name of the budget that you want Amazon Web Services to notify you about. Budget names must be unique within an account.</p>"""
    notification: "capo_budgets.types.notification.Notification"
    """<p>The notification that you want to create.</p>"""
    subscribers: "capo_budgets.types.subscribers.Subscribers"
    """<p>A list of subscribers that you want to associate with the notification. Each notification can have one SNS subscriber and up to 10 email subscribers.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateNotificationRequest) -> dict:
    out: dict = {}
    out["AccountId"] = value["account_id"]
    out["BudgetName"] = value["budget_name"]
    import capo_budgets.types.notification

    out["Notification"] = capo_budgets.types.notification._serialize_aws_json_1_1(
        value["notification"]
    )
    import capo_budgets.types.subscribers

    out["Subscribers"] = capo_budgets.types.subscribers._serialize_aws_json_1_1(
        value["subscribers"]
    )
    return out


def _redact_sensitive(value: CreateNotificationRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "subscribers" in value:
        import capo_budgets.types.subscribers

        out["subscribers"] = capo_budgets.types.subscribers._redact_sensitive(
            value["subscribers"]
        )
    return out
