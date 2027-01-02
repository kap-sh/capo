"""Generated from Smithy shape ``com.amazonaws.devopsagent#UpdateRecommendationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_devops_agent.errors import DeserializationError

if TYPE_CHECKING:
    import capo_devops_agent.types.recommendation


class UpdateRecommendationResponse(TypedDict, closed=True):
    recommendation: "capo_devops_agent.types.recommendation.Recommendation"
    """<p>The updated recommendation</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateRecommendationResponse:
    out: UpdateRecommendationResponse = {}  # type: ignore[typeddict-item]
    if data.get("recommendation") is not None:
        import capo_devops_agent.types.recommendation

        out["recommendation"] = (
            capo_devops_agent.types.recommendation._deserialize_json(
                data["recommendation"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateRecommendationResponse.recommendation required"
        )
    return out
