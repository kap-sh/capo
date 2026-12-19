"""Generated from Smithy shape ``com.amazonaws.sesv2#GetRecommendationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.recommendation_id


class GetRecommendationRequest(TypedDict, closed=True):
    recommendation_id: "capo_sesv2.types.recommendation_id.RecommendationId"
    """<p>The ID of the recommendation to retrieve.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRecommendationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetRecommendationRequest:
    out: GetRecommendationRequest = {}  # type: ignore[typeddict-item]
    if data.get("RecommendationId") is not None:
        out["recommendation_id"] = data["RecommendationId"]
    else:
        out["recommendation_id"] = ""
    return out
