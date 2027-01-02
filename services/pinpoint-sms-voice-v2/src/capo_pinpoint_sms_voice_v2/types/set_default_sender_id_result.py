"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#SetDefaultSenderIdResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.configuration_set_name
    import capo_pinpoint_sms_voice_v2.types.sender_id


class SetDefaultSenderIdResult(TypedDict, closed=True):
    configuration_set_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the updated configuration set.</p>"""
    configuration_set_name: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.configuration_set_name.ConfigurationSetName"
    ]
    """<p>The name of the configuration set that was updated.</p>"""
    sender_id: NotRequired["capo_pinpoint_sms_voice_v2.types.sender_id.SenderId"]
    """<p>The default sender ID to set for the ConfigurationSet.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> SetDefaultSenderIdResult:
    out: SetDefaultSenderIdResult = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationSetArn") is not None:
        out["configuration_set_arn"] = data["ConfigurationSetArn"]
    if data.get("ConfigurationSetName") is not None:
        out["configuration_set_name"] = data["ConfigurationSetName"]
    if data.get("SenderId") is not None:
        out["sender_id"] = data["SenderId"]
    return out
