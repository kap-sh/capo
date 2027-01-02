"""Generated from Smithy shape ``com.amazonaws.iotwireless#LoRaWANJoinEventNotificationConfigurations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.event_notification_topic_status


class LoRaWANJoinEventNotificationConfigurations(TypedDict, closed=True):
    dev_eui_event_topic: NotRequired[
        "capo_iot_wireless.types.event_notification_topic_status.EventNotificationTopicStatus"
    ]
    """<p>Denotes whether the Dev EUI join event topic is enabled or disabled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LoRaWANJoinEventNotificationConfigurations) -> dict:
    out: dict = {}
    if "dev_eui_event_topic" in value:
        import capo_iot_wireless.types.event_notification_topic_status

        out["DevEuiEventTopic"] = (
            capo_iot_wireless.types.event_notification_topic_status._serialize_json(
                value["dev_eui_event_topic"]
            )
        )
    return out


def _deserialize_json(data: dict) -> LoRaWANJoinEventNotificationConfigurations:
    out: LoRaWANJoinEventNotificationConfigurations = {}  # type: ignore[typeddict-item]
    if data.get("DevEuiEventTopic") is not None:
        import capo_iot_wireless.types.event_notification_topic_status

        out["dev_eui_event_topic"] = (
            capo_iot_wireless.types.event_notification_topic_status._deserialize_json(
                data["DevEuiEventTopic"]
            )
        )
    return out
