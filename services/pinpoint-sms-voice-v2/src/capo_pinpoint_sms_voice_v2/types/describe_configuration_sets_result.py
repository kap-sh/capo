"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DescribeConfigurationSetsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.configuration_set_information_list
    import capo_pinpoint_sms_voice_v2.types.next_token


class DescribeConfigurationSetsResult(TypedDict, closed=True):
    configuration_sets: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.configuration_set_information_list.ConfigurationSetInformationList"
    ]
    """<p>An array of ConfigurationSets objects.</p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. If this field is empty then there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeConfigurationSetsResult:
    out: DescribeConfigurationSetsResult = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationSets") is not None:
        import capo_pinpoint_sms_voice_v2.types.configuration_set_information_list

        out["configuration_sets"] = (
            capo_pinpoint_sms_voice_v2.types.configuration_set_information_list._deserialize_aws_json_1_0(
                data["ConfigurationSets"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
