"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#DeleteRecommendationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.recommendation_id


class DeleteRecommendationRequest(TypedDict, closed=True):
    recommendation_id: "capo_bedrock_agentcore.types.recommendation_id.RecommendationId"
    """<p>The unique identifier of the recommendation to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteRecommendationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteRecommendationRequest:
    out: DeleteRecommendationRequest = {}  # type: ignore[typeddict-item]
    if data.get("recommendationId") is not None:
        out["recommendation_id"] = data["recommendationId"]
    else:
        out["recommendation_id"] = ""
    return out
