"""Generated from Smithy shape ``com.amazonaws.iotwireless#LoRaWANJoinResourceTypeEventConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.event_notification_topic_status


class LoRaWANJoinResourceTypeEventConfiguration(TypedDict, closed=True):
    wireless_device_event_topic: NotRequired[
        "capo_iot_wireless.types.event_notification_topic_status.EventNotificationTopicStatus"
    ]
    """<p>Denotes whether the wireless device join event topic is enabled or disabled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LoRaWANJoinResourceTypeEventConfiguration) -> dict:
    out: dict = {}
    if "wireless_device_event_topic" in value:
        import capo_iot_wireless.types.event_notification_topic_status

        out["WirelessDeviceEventTopic"] = (
            capo_iot_wireless.types.event_notification_topic_status._serialize_json(
                value["wireless_device_event_topic"]
            )
        )
    return out


def _deserialize_json(data: dict) -> LoRaWANJoinResourceTypeEventConfiguration:
    out: LoRaWANJoinResourceTypeEventConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("WirelessDeviceEventTopic") is not None:
        import capo_iot_wireless.types.event_notification_topic_status

        out["wireless_device_event_topic"] = (
            capo_iot_wireless.types.event_notification_topic_status._deserialize_json(
                data["WirelessDeviceEventTopic"]
            )
        )
    return out
