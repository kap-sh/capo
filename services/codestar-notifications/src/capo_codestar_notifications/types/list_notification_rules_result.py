"""Generated from Smithy shape ``com.amazonaws.codestarnotifications#ListNotificationRulesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codestar_notifications.types.next_token
    import capo_codestar_notifications.types.notification_rule_batch


class ListNotificationRulesResult(TypedDict, closed=True):
    next_token: NotRequired["capo_codestar_notifications.types.next_token.NextToken"]
    """<p>An enumeration token that can be used in a request to return the next batch of the results.</p>"""
    notification_rules: NotRequired[
        "capo_codestar_notifications.types.notification_rule_batch.NotificationRuleBatch"
    ]
    """<p>The list of notification rules for the Amazon Web Services account, by Amazon Resource Name (ARN) and ID. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListNotificationRulesResult:
    out: ListNotificationRulesResult = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("NotificationRules") is not None:
        import capo_codestar_notifications.types.notification_rule_batch

        out["notification_rules"] = (
            capo_codestar_notifications.types.notification_rule_batch._deserialize_json(
                data["NotificationRules"]
            )
        )
    return out
