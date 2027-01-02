"""Generated from Smithy shape ``com.amazonaws.connect#NotificationSearchSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.instance_id
    import capo_connect.types.notification_content
    import capo_connect.types.notification_id
    import capo_connect.types.notification_priority
    import capo_connect.types.recipient_list
    import capo_connect.types.region_name
    import capo_connect.types.tag_map
    import capo_connect.types.timestamp


class NotificationSearchSummary(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.notification_id.NotificationId"]
    """<p>The unique identifier for the notification.</p>"""
    arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the notification.</p>"""
    instance_id: NotRequired["capo_connect.types.instance_id.InstanceId"]
    """<p>The identifier of the Amazon Connect instance.</p>"""
    content: NotRequired["capo_connect.types.notification_content.NotificationContent"]
    """<p>The localized content of the notification.</p>"""
    priority: NotRequired[
        "capo_connect.types.notification_priority.NotificationPriority"
    ]
    """<p>The priority level of the notification.</p>"""
    recipients: NotRequired["capo_connect.types.recipient_list.RecipientList"]
    """<p>A list of recipient Amazon Resource Names (ARNs).</p>"""
    created_at: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when the notification was created.</p>"""
    expires_at: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when the notification expires.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The AWS Region where the notification was last modified.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp when the notification was last modified.</p>"""
    tags: NotRequired["capo_connect.types.tag_map.TagMap"]
    """<p>The tags associated with the notification.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NotificationSearchSummary:
    out: NotificationSearchSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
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
    if data.get("Recipients") is not None:
        import capo_connect.types.recipient_list

        out["recipients"] = capo_connect.types.recipient_list._deserialize_json(
            data["Recipients"]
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
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp._deserialize_json(
            data["LastModifiedTime"]
        )
    if data.get("Tags") is not None:
        import capo_connect.types.tag_map

        out["tags"] = capo_connect.types.tag_map._deserialize_json(data["Tags"])
    return out
