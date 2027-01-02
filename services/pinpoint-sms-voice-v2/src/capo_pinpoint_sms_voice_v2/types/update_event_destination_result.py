"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#UpdateEventDestinationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.configuration_set_name
    import capo_pinpoint_sms_voice_v2.types.event_destination


class UpdateEventDestinationResult(TypedDict, closed=True):
    configuration_set_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) for the ConfigurationSet that was updated.</p>"""
    configuration_set_name: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.configuration_set_name.ConfigurationSetName"
    ]
    """<p>The name of the configuration set.</p>"""
    event_destination: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.event_destination.EventDestination"
    ]
    """<p>An EventDestination object containing the details of where events will be logged. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateEventDestinationResult:
    out: UpdateEventDestinationResult = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationSetArn") is not None:
        out["configuration_set_arn"] = data["ConfigurationSetArn"]
    if data.get("ConfigurationSetName") is not None:
        out["configuration_set_name"] = data["ConfigurationSetName"]
    if data.get("EventDestination") is not None:
        import capo_pinpoint_sms_voice_v2.types.event_destination

        out["event_destination"] = (
            capo_pinpoint_sms_voice_v2.types.event_destination._deserialize_aws_json_1_0(
                data["EventDestination"]
            )
        )
    return out
