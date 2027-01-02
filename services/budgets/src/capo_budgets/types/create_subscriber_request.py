"""Generated from Smithy shape ``com.amazonaws.budgets#CreateSubscriberRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.account_id
    import capo_budgets.types.budget_name
    import capo_budgets.types.notification
    import capo_budgets.types.subscriber


class CreateSubscriberRequest(TypedDict, closed=True):
    account_id: "capo_budgets.types.account_id.AccountId"
    """<p>The <code>accountId</code> that is associated with the budget that you want to create a subscriber for.</p>"""
    budget_name: "capo_budgets.types.budget_name.BudgetName"
    """<p>The name of the budget that you want to subscribe to. Budget names must be unique within an account.</p>"""
    notification: "capo_budgets.types.notification.Notification"
    """<p>The notification that you want to create a subscriber for.</p>"""
    subscriber: "capo_budgets.types.subscriber.Subscriber"
    """<p>The subscriber that you want to associate with a budget notification.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateSubscriberRequest) -> dict:
    out: dict = {}
    out["AccountId"] = value["account_id"]
    out["BudgetName"] = value["budget_name"]
    import capo_budgets.types.notification

    out["Notification"] = capo_budgets.types.notification._serialize_aws_json_1_1(
        value["notification"]
    )
    import capo_budgets.types.subscriber

    out["Subscriber"] = capo_budgets.types.subscriber._serialize_aws_json_1_1(
        value["subscriber"]
    )
    return out


def _redact_sensitive(value: CreateSubscriberRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "subscriber" in value:
        import capo_budgets.types.subscriber

        out["subscriber"] = capo_budgets.types.subscriber._redact_sensitive(
            value["subscriber"]
        )
    return out
