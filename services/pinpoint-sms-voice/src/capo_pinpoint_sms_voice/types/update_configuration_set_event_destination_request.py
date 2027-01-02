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
def _serialize_json(value: UpdateConfigurationSetEventDestinationRequest) -> dict:
    out: dict = {}
    if "event_destination" in value:
        import capo_pinpoint_sms_voice.types.event_destination_definition

        out["EventDestination"] = (
            capo_pinpoint_sms_voice.types.event_destination_definition._serialize_json(
                value["event_destination"]
            )
        )
    return out
