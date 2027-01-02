"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DescribeProtectConfigurationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.next_token
    import capo_pinpoint_sms_voice_v2.types.protect_configuration_information_list


class DescribeProtectConfigurationsResult(TypedDict, closed=True):
    protect_configurations: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.protect_configuration_information_list.ProtectConfigurationInformationList"
    ]
    """<p>An array of ProtectConfigurationInformation objects that contain the details for the request. </p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. You don't need to supply a value for this field in the initial request.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeProtectConfigurationsResult:
    out: DescribeProtectConfigurationsResult = {}  # type: ignore[typeddict-item]
    if data.get("ProtectConfigurations") is not None:
        import capo_pinpoint_sms_voice_v2.types.protect_configuration_information_list

        out["protect_configurations"] = (
            capo_pinpoint_sms_voice_v2.types.protect_configuration_information_list._deserialize_aws_json_1_0(
                data["ProtectConfigurations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
