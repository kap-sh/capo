"""Generated from Smithy shape ``com.amazonaws.codestarnotifications#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codestar_notifications.types.notification_rule_arn
    import capo_codestar_notifications.types.tags


class TagResourceRequest(TypedDict, closed=True):
    arn: "capo_codestar_notifications.types.notification_rule_arn.NotificationRuleArn"
    """<p>The Amazon Resource Name (ARN) of the notification rule to tag.</p>"""
    tags: "capo_codestar_notifications.types.tags.Tags"
    """<p>The list of tags to associate with the resource. Tag key names cannot start with "<code>aws</code>".</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    import capo_codestar_notifications.types.tags

    out["Tags"] = capo_codestar_notifications.types.tags._serialize_json(value["tags"])
    return out
