"""Generated from Smithy shape ``com.amazonaws.budgets#NotificationWithSubscribers``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.notification
    import capo_budgets.types.subscribers


class NotificationWithSubscribers(TypedDict, closed=True):
    notification: "capo_budgets.types.notification.Notification"
    """<p>The notification that's associated with a budget.</p>"""
    subscribers: "capo_budgets.types.subscribers.Subscribers"
    """<p>A list of subscribers who are subscribed to this notification.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: NotificationWithSubscribers) -> dict:
    out: dict = {}
    import capo_budgets.types.notification

    out["Notification"] = capo_budgets.types.notification._serialize_aws_json_1_1(
        value["notification"]
    )
    import capo_budgets.types.subscribers

    out["Subscribers"] = capo_budgets.types.subscribers._serialize_aws_json_1_1(
        value["subscribers"]
    )
    return out


def _redact_sensitive(value: NotificationWithSubscribers) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "subscribers" in value:
        import capo_budgets.types.subscribers

        out["subscribers"] = capo_budgets.types.subscribers._redact_sensitive(
            value["subscribers"]
        )
    return out
