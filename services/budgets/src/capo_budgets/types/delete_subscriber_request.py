"""Generated from Smithy shape ``com.amazonaws.budgets#DeleteSubscriberRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.account_id
    import capo_budgets.types.budget_name
    import capo_budgets.types.notification
    import capo_budgets.types.subscriber


class DeleteSubscriberRequest(TypedDict, closed=True):
    account_id: "capo_budgets.types.account_id.AccountId"
    """<p>The <code>accountId</code> that is associated with the budget whose subscriber you want to delete.</p>"""
    budget_name: "capo_budgets.types.budget_name.BudgetName"
    """<p>The name of the budget whose subscriber you want to delete.</p>"""
    notification: "capo_budgets.types.notification.Notification"
    """<p>The notification whose subscriber you want to delete.</p>"""
    subscriber: "capo_budgets.types.subscriber.Subscriber"
    """<p>The subscriber that you want to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteSubscriberRequest) -> dict:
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


def _redact_sensitive(value: DeleteSubscriberRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "subscriber" in value:
        import capo_budgets.types.subscriber

        out["subscriber"] = capo_budgets.types.subscriber._redact_sensitive(
            value["subscriber"]
        )
    return out
