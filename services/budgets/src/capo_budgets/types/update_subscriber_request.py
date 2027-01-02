"""Generated from Smithy shape ``com.amazonaws.budgets#UpdateSubscriberRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.account_id
    import capo_budgets.types.budget_name
    import capo_budgets.types.notification
    import capo_budgets.types.subscriber


class UpdateSubscriberRequest(TypedDict, closed=True):
    account_id: "capo_budgets.types.account_id.AccountId"
    """<p>The <code>accountId</code> that is associated with the budget whose subscriber you want to update.</p>"""
    budget_name: "capo_budgets.types.budget_name.BudgetName"
    """<p>The name of the budget whose subscriber you want to update.</p>"""
    notification: "capo_budgets.types.notification.Notification"
    """<p>The notification whose subscriber you want to update.</p>"""
    old_subscriber: "capo_budgets.types.subscriber.Subscriber"
    """<p>The previous subscriber that is associated with a budget notification.</p>"""
    new_subscriber: "capo_budgets.types.subscriber.Subscriber"
    """<p>The updated subscriber that is associated with a budget notification.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateSubscriberRequest) -> dict:
    out: dict = {}
    out["AccountId"] = value["account_id"]
    out["BudgetName"] = value["budget_name"]
    import capo_budgets.types.notification

    out["Notification"] = capo_budgets.types.notification._serialize_aws_json_1_1(
        value["notification"]
    )
    import capo_budgets.types.subscriber

    out["OldSubscriber"] = capo_budgets.types.subscriber._serialize_aws_json_1_1(
        value["old_subscriber"]
    )
    import capo_budgets.types.subscriber

    out["NewSubscriber"] = capo_budgets.types.subscriber._serialize_aws_json_1_1(
        value["new_subscriber"]
    )
    return out


def _redact_sensitive(value: UpdateSubscriberRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "old_subscriber" in value:
        import capo_budgets.types.subscriber

        out["old_subscriber"] = capo_budgets.types.subscriber._redact_sensitive(
            value["old_subscriber"]
        )
    if "new_subscriber" in value:
        import capo_budgets.types.subscriber

        out["new_subscriber"] = capo_budgets.types.subscriber._redact_sensitive(
            value["new_subscriber"]
        )
    return out
