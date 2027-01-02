"""Generated from Smithy shape ``com.amazonaws.codestarnotifications#DeleteNotificationRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codestar_notifications.types.notification_rule_arn


class DeleteNotificationRuleRequest(TypedDict, closed=True):
    arn: "capo_codestar_notifications.types.notification_rule_arn.NotificationRuleArn"
    """<p>The Amazon Resource Name (ARN) of the notification rule you want to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteNotificationRuleRequest) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    return out
