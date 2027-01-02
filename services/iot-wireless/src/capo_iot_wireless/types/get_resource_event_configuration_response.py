"""Generated from Smithy shape ``com.amazonaws.iotwireless#GetResourceEventConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.connection_status_event_configuration
    import capo_iot_wireless.types.device_registration_state_event_configuration
    import capo_iot_wireless.types.join_event_configuration
    import capo_iot_wireless.types.message_delivery_status_event_configuration
    import capo_iot_wireless.types.proximity_event_configuration


class GetResourceEventConfigurationResponse(TypedDict, closed=True):
    device_registration_state: NotRequired[
        "capo_iot_wireless.types.device_registration_state_event_configuration.DeviceRegistrationStateEventConfiguration"
    ]
    """<p>Event configuration for the device registration state event.</p>"""
    proximity: NotRequired[
        "capo_iot_wireless.types.proximity_event_configuration.ProximityEventConfiguration"
    ]
    """<p>Event configuration for the proximity event.</p>"""
    join: NotRequired[
        "capo_iot_wireless.types.join_event_configuration.JoinEventConfiguration"
    ]
    """<p>Event configuration for the join event.</p>"""
    connection_status: NotRequired[
        "capo_iot_wireless.types.connection_status_event_configuration.ConnectionStatusEventConfiguration"
    ]
    """<p>Event configuration for the connection status event.</p>"""
    message_delivery_status: NotRequired[
        "capo_iot_wireless.types.message_delivery_status_event_configuration.MessageDeliveryStatusEventConfiguration"
    ]
    """<p>Event configuration for the message delivery status event.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetResourceEventConfigurationResponse:
    out: GetResourceEventConfigurationResponse = {}  # type: ignore[typeddict-item]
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
