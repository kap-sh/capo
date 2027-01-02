"""Generated from Smithy shape ``com.amazonaws.personalizeruntime#GetActionRecommendationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize_runtime.types.action_list
    import capo_personalize_runtime.types.recommendation_id


class GetActionRecommendationsResponse(TypedDict, closed=True):
    action_list: NotRequired["capo_personalize_runtime.types.action_list.ActionList"]
    """<p>A list of action recommendations sorted in descending order by prediction score. There can be a maximum of 100 actions in the list. For information about action scores, see <a href="https://docs.aws.amazon.com/personalize/latest/dg/how-action-recommendation-scoring-works.html">How action recommendation scoring works</a>.</p>"""
    recommendation_id: NotRequired[
        "capo_personalize_runtime.types.recommendation_id.RecommendationID"
    ]
    """<p>The ID of the recommendation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetActionRecommendationsResponse:
    out: GetActionRecommendationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("actionList") is not None:
        import capo_personalize_runtime.types.action_list

        out["action_list"] = (
            capo_personalize_runtime.types.action_list._deserialize_json(
                data["actionList"]
            )
        )
    if data.get("recommendationId") is not None:
        out["recommendation_id"] = data["recommendationId"]
    return out
