"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#DescribeRcsAgentsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.max_results
    import capo_pinpoint_sms_voice_v2.types.next_token
    import capo_pinpoint_sms_voice_v2.types.owner
    import capo_pinpoint_sms_voice_v2.types.rcs_agent_filter_list
    import capo_pinpoint_sms_voice_v2.types.rcs_agent_id_list


class DescribeRcsAgentsRequest(TypedDict, closed=True):
    rcs_agent_ids: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.rcs_agent_id_list.RcsAgentIdList"
    ]
    """<p>An array of unique identifiers for the RCS agents. This is an array of strings that can be either the RcsAgentId or RcsAgentArn.</p>"""
    owner: NotRequired["capo_pinpoint_sms_voice_v2.types.owner.Owner"]
    """<p>Use <code>SELF</code> to filter the list of RCS agents to ones your account owns or use <code>SHARED</code> to filter on RCS agents shared with your account. The <code>Owner</code> and <code>RcsAgentIds</code> parameters can't be used at the same time.</p>"""
    filters: NotRequired[
        "capo_pinpoint_sms_voice_v2.types.rcs_agent_filter_list.RcsAgentFilterList"
    ]
    """<p>An array of RcsAgentFilter objects to filter the results.</p>"""
    next_token: NotRequired["capo_pinpoint_sms_voice_v2.types.next_token.NextToken"]
    """<p>The token to be used for the next set of paginated results. You don't need to supply a value for this field in the initial request.</p>"""
    max_results: NotRequired["capo_pinpoint_sms_voice_v2.types.max_results.MaxResults"]
    """<p>The maximum number of results to return per each request.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DescribeRcsAgentsRequest) -> dict:
    out: dict = {}
    if "rcs_agent_ids" in value:
        import capo_pinpoint_sms_voice_v2.types.rcs_agent_id_list

        out["RcsAgentIds"] = (
            capo_pinpoint_sms_voice_v2.types.rcs_agent_id_list._serialize_aws_json_1_0(
                value["rcs_agent_ids"]
            )
        )
    if "owner" in value:
        out["Owner"] = value["owner"]
    if "filters" in value:
        import capo_pinpoint_sms_voice_v2.types.rcs_agent_filter_list

        out["Filters"] = (
            capo_pinpoint_sms_voice_v2.types.rcs_agent_filter_list._serialize_aws_json_1_0(
                value["filters"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
