"""Generated from Smithy shape ``com.amazonaws.iotwireless#EventConfigurationItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.event_notification_item_configurations
    import capo_iot_wireless.types.event_notification_partner_type
    import capo_iot_wireless.types.identifier
    import capo_iot_wireless.types.identifier_type


class EventConfigurationItem(TypedDict, closed=True):
    identifier: NotRequired["capo_iot_wireless.types.identifier.Identifier"]
    """<p>Resource identifier opted in for event messaging.</p>"""
    identifier_type: NotRequired[
        "capo_iot_wireless.types.identifier_type.IdentifierType"
    ]
    """<p>Identifier type of the particular resource identifier for event configuration.</p>"""
    partner_type: NotRequired[
        "capo_iot_wireless.types.event_notification_partner_type.EventNotificationPartnerType"
    ]
    """<p>Partner type of the resource if the identifier type is PartnerAccountId.</p>"""
    events: NotRequired[
        "capo_iot_wireless.types.event_notification_item_configurations.EventNotificationItemConfigurations"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EventConfigurationItem:
    out: EventConfigurationItem = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    if data.get("IdentifierType") is not None:
        import capo_iot_wireless.types.identifier_type

        out["identifier_type"] = (
            capo_iot_wireless.types.identifier_type._deserialize_json(
                data["IdentifierType"]
            )
        )
    if data.get("PartnerType") is not None:
        import capo_iot_wireless.types.event_notification_partner_type

        out["partner_type"] = (
            capo_iot_wireless.types.event_notification_partner_type._deserialize_json(
                data["PartnerType"]
            )
        )
    if data.get("Events") is not None:
        import capo_iot_wireless.types.event_notification_item_configurations

        out["events"] = (
            capo_iot_wireless.types.event_notification_item_configurations._deserialize_json(
                data["Events"]
            )
        )
    return out
