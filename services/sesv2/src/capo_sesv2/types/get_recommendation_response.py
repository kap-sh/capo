"""Generated from Smithy shape ``com.amazonaws.sesv2#GetRecommendationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_sesv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_sesv2.types.recommendation_details


class GetRecommendationResponse(TypedDict, closed=True):
    recommendation: "capo_sesv2.types.recommendation_details.RecommendationDetails"
    """<p>The details of the requested recommendation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRecommendationResponse) -> dict:
    out: dict = {}
    import capo_sesv2.types.recommendation_details

    out["Recommendation"] = capo_sesv2.types.recommendation_details.serialize_json(
        value["recommendation"]
    )
    return out


def deserialize_json(data: dict) -> GetRecommendationResponse:
    out: GetRecommendationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Recommendation") is not None:
        import capo_sesv2.types.recommendation_details

        out["recommendation"] = (
            capo_sesv2.types.recommendation_details.deserialize_json(
                data["Recommendation"]
            )
        )
    else:
        raise DeserializationError("GetRecommendationResponse.recommendation required")
    return out
