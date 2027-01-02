"""Generated from Smithy shape ``com.amazonaws.connect#UpdateNotificationContentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id
    import capo_connect.types.notification_content
    import capo_connect.types.notification_id


class UpdateNotificationContentRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Amazon Connect instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    notification_id: "capo_connect.types.notification_id.NotificationId"
    """<p>The unique identifier for the notification to update.</p>"""
    content: "capo_connect.types.notification_content.NotificationContent"
    """<p>The updated localized content of the notification. A map of locale codes and values. Maximum 500 visible characters per locale.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateNotificationContentRequest) -> dict:
    out: dict = {}
    import capo_connect.types.notification_content

    out["Content"] = capo_connect.types.notification_content._serialize_json(
        value["content"]
    )
    return out
