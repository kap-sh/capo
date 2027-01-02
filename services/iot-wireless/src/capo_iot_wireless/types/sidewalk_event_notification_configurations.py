"""Generated from Smithy shape ``com.amazonaws.iotwireless#SidewalkEventNotificationConfigurations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.event_notification_topic_status


class SidewalkEventNotificationConfigurations(TypedDict, closed=True):
    amazon_id_event_topic: NotRequired[
        "capo_iot_wireless.types.event_notification_topic_status.EventNotificationTopicStatus"
    ]
    """<p>Denotes whether the Amazon ID event topic is enabled or disabled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SidewalkEventNotificationConfigurations) -> dict:
    out: dict = {}
    if "amazon_id_event_topic" in value:
        import capo_iot_wireless.types.event_notification_topic_status

        out["AmazonIdEventTopic"] = (
            capo_iot_wireless.types.event_notification_topic_status._serialize_json(
                value["amazon_id_event_topic"]
            )
        )
    return out


def _deserialize_json(data: dict) -> SidewalkEventNotificationConfigurations:
    out: SidewalkEventNotificationConfigurations = {}  # type: ignore[typeddict-item]
    if data.get("AmazonIdEventTopic") is not None:
        import capo_iot_wireless.types.event_notification_topic_status

        out["amazon_id_event_topic"] = (
            capo_iot_wireless.types.event_notification_topic_status._deserialize_json(
                data["AmazonIdEventTopic"]
            )
        )
    return out
