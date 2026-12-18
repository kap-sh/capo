"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoice#UpdateConfigurationSetEventDestinationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice.types.__string
    import capo_pinpoint_sms_voice.types.event_destination_definition


class UpdateConfigurationSetEventDestinationRequest(TypedDict, closed=True):
    configuration_set_name: "capo_pinpoint_sms_voice.types.__string.__string"
    """ConfigurationSetName"""
    event_destination: NotRequired[
        "capo_pinpoint_sms_voice.types.event_destination_definition.EventDestinationDefinition"
    ]
    event_destination_name: "capo_pinpoint_sms_voice.types.__string.__string"
    """EventDestinationName"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateConfigurationSetEventDestinationRequest) -> dict:
    out: dict = {}
    if "event_destination" in value:
        import capo_pinpoint_sms_voice.types.event_destination_definition

        out["EventDestination"] = (
            capo_pinpoint_sms_voice.types.event_destination_definition.serialize_json(
                value["event_destination"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateConfigurationSetEventDestinationRequest:
    out: UpdateConfigurationSetEventDestinationRequest = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationSetName") is not None:
        out["configuration_set_name"] = data["ConfigurationSetName"]
    else:
        out["configuration_set_name"] = ""
    if data.get("EventDestination") is not None:
        import capo_pinpoint_sms_voice.types.event_destination_definition

        out["event_destination"] = (
            capo_pinpoint_sms_voice.types.event_destination_definition.deserialize_json(
                data["EventDestination"]
            )
        )
    if data.get("EventDestinationName") is not None:
        out["event_destination_name"] = data["EventDestinationName"]
    else:
        out["event_destination_name"] = ""
    return out
