"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DescribeRcsAgentsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.next_token
    import capo_pinpoint_sms_voice_v2.types.rcs_agent_information_list


class DescribeRcsAgentsResult(TypedDict, closed=True):
    rcs_agents: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.rcs_agent_information_list.RcsAgentInformationList"
    ]
    """<p>An array of RcsAgentInformation objects that contain the details for the requested RCS agents.</p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. If this field is empty then there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeRcsAgentsResult:
    out: DescribeRcsAgentsResult = {}  # type: ignore[typeddict-item]
    if data.get("RcsAgents") is not None:
        import capo_pinpoint_sms_voice_v2.types.rcs_agent_information_list

        out["rcs_agents"] = (
            capo_pinpoint_sms_voice_v2.types.rcs_agent_information_list._deserialize_aws_json_1_0(
                data["RcsAgents"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
