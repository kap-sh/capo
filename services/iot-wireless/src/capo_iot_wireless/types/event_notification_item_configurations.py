"""Generated from Smithy shape ``com.amazonaws.iotwireless#EventNotificationItemConfigurations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.connection_status_event_configuration
    import capo_iot_wireless.types.device_registration_state_event_configuration
    import capo_iot_wireless.types.join_event_configuration
    import capo_iot_wireless.types.message_delivery_status_event_configuration
    import capo_iot_wireless.types.proximity_event_configuration


class EventNotificationItemConfigurations(TypedDict, closed=True):
    device_registration_state: NotRequired[
        "capo_iot_wireless.types.device_registration_state_event_configuration.DeviceRegistrationStateEventConfiguration"
    ]
    """<p>Device registration state event configuration for an event configuration item.</p>"""
    proximity: NotRequired[
        "capo_iot_wireless.types.proximity_event_configuration.ProximityEventConfiguration"
    ]
    """<p>Proximity event configuration for an event configuration item.</p>"""
    join: NotRequired[
        "capo_iot_wireless.types.join_event_configuration.JoinEventConfiguration"
    ]
    """<p>Join event configuration for an event configuration item.</p>"""
    connection_status: NotRequired[
        "capo_iot_wireless.types.connection_status_event_configuration.ConnectionStatusEventConfiguration"
    ]
    """<p>Connection status event configuration for an event configuration item.</p>"""
    message_delivery_status: NotRequired[
        "capo_iot_wireless.types.message_delivery_status_event_configuration.MessageDeliveryStatusEventConfiguration"
    ]
    """<p>Message delivery status event configuration for an event configuration item.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EventNotificationItemConfigurations:
    out: EventNotificationItemConfigurations = {}  # type: ignore[typeddict-item]
    if data.get("DeviceRegistrationState") is not None:
        import capo_iot_wireless.types.device_registration_state_event_configuration

        out["device_registration_state"] = (
            capo_iot_wireless.types.device_registration_state_event_configuration._deserialize_json(
                data["DeviceRegistrationState"]
            )
        )
    if data.get("Proximity") is not None:
        import capo_iot_wireless.types.proximity_event_configuration

        out["proximity"] = (
            capo_iot_wireless.types.proximity_event_configuration._deserialize_json(
                data["Proximity"]
            )
        )
    if data.get("Join") is not None:
        import capo_iot_wireless.types.join_event_configuration

        out["join"] = (
            capo_iot_wireless.types.join_event_configuration._deserialize_json(
                data["Join"]
            )
        )
    if data.get("ConnectionStatus") is not None:
        import capo_iot_wireless.types.connection_status_event_configuration

        out["connection_status"] = (
            capo_iot_wireless.types.connection_status_event_configuration._deserialize_json(
                data["ConnectionStatus"]
            )
        )
    if data.get("MessageDeliveryStatus") is not None:
        import capo_iot_wireless.types.message_delivery_status_event_configuration

        out["message_delivery_status"] = (
            capo_iot_wireless.types.message_delivery_status_event_configuration._deserialize_json(
                data["MessageDeliveryStatus"]
            )
        )
    return out
