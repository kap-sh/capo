"""Generated from Smithy shape ``com.amazonaws.sesv2#UpdateRecommendationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.recommendation_decision
    import capo_sesv2.types.recommendation_id


class UpdateRecommendationRequest(TypedDict, closed=True):
    recommendation_id: "capo_sesv2.types.recommendation_id.RecommendationId"
    """<p>The ID of the recommendation that you decide on.</p>"""
    status: NotRequired[
        "capo_sesv2.types.recommendation_decision.RecommendationDecision"
    ]
    """<p>Your decision. Specify <code>ACCEPTED</code> or <code>REJECTED</code>. Omitting <code>Status</code> returns <code>BadRequestException</code>.</p> <p> <code>REVERTED</code> is reserved. Sending it for an existing action returns <code>ConflictException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateRecommendationRequest) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_sesv2.types.recommendation_decision

        out["Status"] = capo_sesv2.types.recommendation_decision.serialize_json(
            value["status"]
        )
    return out


def deserialize_json(data: dict) -> UpdateRecommendationRequest:
    out: UpdateRecommendationRequest = {}  # type: ignore[typeddict-item]
    if data.get("RecommendationId") is not None:
        out["recommendation_id"] = data["RecommendationId"]
    else:
        out["recommendation_id"] = ""
    if data.get("Status") is not None:
        import capo_sesv2.types.recommendation_decision

        out["status"] = capo_sesv2.types.recommendation_decision.deserialize_json(
            data["Status"]
        )
    return out
