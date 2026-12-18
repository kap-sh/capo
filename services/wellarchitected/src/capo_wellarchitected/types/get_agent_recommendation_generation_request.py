"""Generated from Smithy shape ``com.amazonaws.wellarchitected#GetAgentRecommendationGenerationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.agent_profile_arn
    import capo_wellarchitected.types.uuid


class GetAgentRecommendationGenerationRequest(TypedDict, closed=True):
    profile_arn: "capo_wellarchitected.types.agent_profile_arn.AgentProfileArn"
    """<p>The ARN of the optimization profile associated with this generation.</p>"""
    generation_id: "capo_wellarchitected.types.uuid.UUID"
    """<p>The unique identifier of the recommendation generation to retrieve.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAgentRecommendationGenerationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAgentRecommendationGenerationRequest:
    out: GetAgentRecommendationGenerationRequest = {}  # type: ignore[typeddict-item]
    if data.get("profileArn") is not None:
        out["profile_arn"] = data["profileArn"]
    else:
        out["profile_arn"] = ""
    if data.get("generationId") is not None:
        out["generation_id"] = data["generationId"]
    else:
        out["generation_id"] = ""
    return out
