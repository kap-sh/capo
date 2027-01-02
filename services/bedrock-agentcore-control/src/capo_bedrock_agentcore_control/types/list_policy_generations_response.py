"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ListPolicyGenerationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.next_token
    import capo_bedrock_agentcore_control.types.policy_generations


class ListPolicyGenerationsResponse(TypedDict, closed=True):
    policy_generations: (
        "capo_bedrock_agentcore_control.types.policy_generations.PolicyGenerations"
    )
    """<p>An array of policy generation objects that match the specified criteria.</p>"""
    next_token: NotRequired["capo_bedrock_agentcore_control.types.next_token.NextToken"]
    """<p>A pagination token for retrieving additional policy generations if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPolicyGenerationsResponse:
    out: ListPolicyGenerationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("policyGenerations") is not None:
        import capo_bedrock_agentcore_control.types.policy_generations

        out["policy_generations"] = (
            capo_bedrock_agentcore_control.types.policy_generations._deserialize_json(
                data["policyGenerations"]
            )
        )
    else:
        out["policy_generations"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
