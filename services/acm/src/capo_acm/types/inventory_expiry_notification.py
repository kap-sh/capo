"""Generated from Smithy shape ``com.amazonaws.acm#InventoryExpiryNotification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.inventory_boolean
    import capo_acm.types.inventory_notification_channel
    import capo_acm.types.inventory_notification_frequency
    import capo_acm.types.inventory_notification_topic_arn


class InventoryExpiryNotification(TypedDict, closed=True):
    enabled: NotRequired["capo_acm.types.inventory_boolean.InventoryBoolean"]
    """Whether notifications are sent. Defaults to false. When true, Channel and TopicArn are required."""
    channel: NotRequired[
        "capo_acm.types.inventory_notification_channel.InventoryNotificationChannel"
    ]
    """Where notifications are delivered. Set together with TopicArn."""
    topic_arn: NotRequired[
        "capo_acm.types.inventory_notification_topic_arn.InventoryNotificationTopicArn"
    ]
    """The Amazon SNS topic to publish to. Set together with Channel."""
    lead_time_days: NotRequired["int"]
    """Days before NotAfter that notifications start: 7, 30, 60, or 90. Defaults to 7."""
    frequency: NotRequired[
        "capo_acm.types.inventory_notification_frequency.InventoryNotificationFrequency"
    ]
    """How often a notification is sent for a certificate within LeadTimeDays. Defaults to ONCE."""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryExpiryNotification) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    if "channel" in value:
        import capo_acm.types.inventory_notification_channel

        out["Channel"] = (
            capo_acm.types.inventory_notification_channel._serialize_aws_json_1_1(
                value["channel"]
            )
        )
    if "topic_arn" in value:
        out["TopicArn"] = value["topic_arn"]
    if "lead_time_days" in value:
        out["LeadTimeDays"] = value["lead_time_days"]
    if "frequency" in value:
        import capo_acm.types.inventory_notification_frequency

        out["Frequency"] = (
            capo_acm.types.inventory_notification_frequency._serialize_aws_json_1_1(
                value["frequency"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> InventoryExpiryNotification:
    out: InventoryExpiryNotification = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("Channel") is not None:
        import capo_acm.types.inventory_notification_channel

        out["channel"] = (
            capo_acm.types.inventory_notification_channel._deserialize_aws_json_1_1(
                data["Channel"]
            )
        )
    if data.get("TopicArn") is not None:
        out["topic_arn"] = data["TopicArn"]
    if data.get("LeadTimeDays") is not None:
        out["lead_time_days"] = data["LeadTimeDays"]
    if data.get("Frequency") is not None:
        import capo_acm.types.inventory_notification_frequency

        out["frequency"] = (
            capo_acm.types.inventory_notification_frequency._deserialize_aws_json_1_1(
                data["Frequency"]
            )
        )
    return out
