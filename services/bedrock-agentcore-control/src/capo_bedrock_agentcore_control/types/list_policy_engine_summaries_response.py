"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ListPolicyEngineSummariesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.next_token
    import capo_bedrock_agentcore_control.types.policy_engine_summary_list


class ListPolicyEngineSummariesResponse(TypedDict, closed=True):
    policy_engines: "capo_bedrock_agentcore_control.types.policy_engine_summary_list.PolicyEngineSummaryList"
    """<p>An array of policy engine summary objects that exist in the account. Each summary contains resource identifiers, status, and timestamps without customer-encrypted content.</p>"""
    next_token: NotRequired["capo_bedrock_agentcore_control.types.next_token.NextToken"]
    """<p>A pagination token that can be used in subsequent <a href="https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_ListPolicyEngineSummaries.html">ListPolicyEngineSummaries</a> calls to retrieve additional results. This token is only present when there are more results available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPolicyEngineSummariesResponse:
    out: ListPolicyEngineSummariesResponse = {}  # type: ignore[typeddict-item]
    if data.get("policyEngines") is not None:
        import capo_bedrock_agentcore_control.types.policy_engine_summary_list

        out["policy_engines"] = (
            capo_bedrock_agentcore_control.types.policy_engine_summary_list._deserialize_json(
                data["policyEngines"]
            )
        )
    else:
        out["policy_engines"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
