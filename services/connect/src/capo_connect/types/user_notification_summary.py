"""Generated from Smithy shape ``com.amazonaws.connect#UserNotificationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.agent_id
    import capo_connect.types.instance_id
    import capo_connect.types.notification_content
    import capo_connect.types.notification_id
    import capo_connect.types.notification_priority
    import capo_connect.types.notification_source
    import capo_connect.types.notification_status
    import capo_connect.types.timestamp


class UserNotificationSummary(TypedDict, closed=True):
    notification_id: NotRequired["capo_connect.types.notification_id.NotificationId"]
    """<p>The unique identifier for the notification.</p>"""
    notification_status: NotRequired[
        "capo_connect.types.notification_status.NotificationStatus"
    ]
    """<p>The status of the notification for this user. Valid values are READ, UNREAD, and HIDDEN.</p>"""
    instance_id: NotRequired["capo_connect.types.instance_id.InstanceId"]
    """<p>The identifier of the Amazon Connect instance.</p>"""
    recipient_id: NotRequired["capo_connect.types.agent_id.AgentId"]
    """<p>The identifier of the recipient user.</p>"""
    content: NotRequired["capo_connect.types.notification_content.NotificationContent"]
    """<p>The localized content of the notification.</p>"""
    priority: NotRequired[
        "capo_connect.types.notification_priority.NotificationPriority"
    ]
    """<p>The priority level of the notification.</p>"""
    source: NotRequired["capo_connect.types.notification_source.NotificationSource"]
    """<p>The source that created the notification. Valid values are CUSTOMER, RULES, and SYSTEM.</p>"""
    created_at: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when the notification was created.</p>"""
    expires_at: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when the notification expires.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UserNotificationSummary:
    out: UserNotificationSummary = {}  # type: ignore[typeddict-item]
    if data.get("NotificationId") is not None:
        out["notification_id"] = data["NotificationId"]
    if data.get("NotificationStatus") is not None:
        import capo_connect.types.notification_status

        out["notification_status"] = (
            capo_connect.types.notification_status._deserialize_json(
                data["NotificationStatus"]
            )
        )
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    if data.get("RecipientId") is not None:
        out["recipient_id"] = data["RecipientId"]
    if data.get("Content") is not None:
        import capo_connect.types.notification_content

        out["content"] = capo_connect.types.notification_content._deserialize_json(
            data["Content"]
        )
    if data.get("Priority") is not None:
        import capo_connect.types.notification_priority

        out["priority"] = capo_connect.types.notification_priority._deserialize_json(
            data["Priority"]
        )
    if data.get("Source") is not None:
        import capo_connect.types.notification_source

        out["source"] = capo_connect.types.notification_source._deserialize_json(
            data["Source"]
        )
    if data.get("CreatedAt") is not None:
        import capo_connect.types.timestamp

        out["created_at"] = capo_connect.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("ExpiresAt") is not None:
        import capo_connect.types.timestamp

        out["expires_at"] = capo_connect.types.timestamp._deserialize_json(
            data["ExpiresAt"]
        )
    return out
