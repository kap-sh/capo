"""Generated from Smithy shape ``com.amazonaws.codestarnotifications#CreateNotificationRuleResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codestar_notifications.types.notification_rule_arn


class CreateNotificationRuleResult(TypedDict, closed=True):
    arn: NotRequired[
        "capo_codestar_notifications.types.notification_rule_arn.NotificationRuleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the notification rule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateNotificationRuleResult:
    out: CreateNotificationRuleResult = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out
