"""Generated from Smithy shape ``com.amazonaws.codestarnotifications#NotificationRuleSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codestar_notifications.types.notification_rule_arn
    import capo_codestar_notifications.types.notification_rule_id


class NotificationRuleSummary(TypedDict, closed=True):
    id: NotRequired[
        "capo_codestar_notifications.types.notification_rule_id.NotificationRuleId"
    ]
    """<p>The unique ID of the notification rule.</p>"""
    arn: NotRequired[
        "capo_codestar_notifications.types.notification_rule_arn.NotificationRuleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the notification rule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NotificationRuleSummary:
    out: NotificationRuleSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
