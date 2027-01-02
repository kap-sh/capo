"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#GetRecommendationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.recommendation_id


class GetRecommendationRequest(TypedDict, closed=True):
    recommendation_id: "capo_bedrock_agentcore.types.recommendation_id.RecommendationId"
    """<p>The unique identifier of the recommendation to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetRecommendationRequest) -> dict:
    out: dict = {}
    return out
