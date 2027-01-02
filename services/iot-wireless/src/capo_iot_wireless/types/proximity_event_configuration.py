"""Generated from Smithy shape ``com.amazonaws.iotwireless#ProximityEventConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.event_notification_topic_status
    import capo_iot_wireless.types.sidewalk_event_notification_configurations


class ProximityEventConfiguration(TypedDict, closed=True):
    sidewalk: NotRequired[
        "capo_iot_wireless.types.sidewalk_event_notification_configurations.SidewalkEventNotificationConfigurations"
    ]
    """<p>Proximity event configuration object for enabling or disabling Sidewalk related event topics.</p>"""
    wireless_device_id_event_topic: NotRequired[
        "capo_iot_wireless.types.event_notification_topic_status.EventNotificationTopicStatus"
    ]
    """<p>Denotes whether the wireless device ID proximity event topic is enabled or disabled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ProximityEventConfiguration) -> dict:
    out: dict = {}
    if "sidewalk" in value:
        import capo_iot_wireless.types.sidewalk_event_notification_configurations

        out["Sidewalk"] = (
            capo_iot_wireless.types.sidewalk_event_notification_configurations._serialize_json(
                value["sidewalk"]
            )
        )
    if "wireless_device_id_event_topic" in value:
        import capo_iot_wireless.types.event_notification_topic_status

        out["WirelessDeviceIdEventTopic"] = (
            capo_iot_wireless.types.event_notification_topic_status._serialize_json(
                value["wireless_device_id_event_topic"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ProximityEventConfiguration:
    out: ProximityEventConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Sidewalk") is not None:
        import capo_iot_wireless.types.sidewalk_event_notification_configurations

        out["sidewalk"] = (
            capo_iot_wireless.types.sidewalk_event_notification_configurations._deserialize_json(
                data["Sidewalk"]
            )
        )
    if data.get("WirelessDeviceIdEventTopic") is not None:
        import capo_iot_wireless.types.event_notification_topic_status

        out["wireless_device_id_event_topic"] = (
            capo_iot_wireless.types.event_notification_topic_status._deserialize_json(
                data["WirelessDeviceIdEventTopic"]
            )
        )
    return out
