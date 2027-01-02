"""Generated from Smithy shape ``com.amazonaws.iot#GetBehaviorModelTrainingSummariesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.behavior_model_training_summaries
    import capo_iot.types.next_token


class GetBehaviorModelTrainingSummariesResponse(TypedDict, closed=True):
    summaries: NotRequired[
        "capo_iot.types.behavior_model_training_summaries.BehaviorModelTrainingSummaries"
    ]
    """<p> A list of all ML Detect behaviors and their model status for a given Security Profile. </p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p> A token that can be used to retrieve the next set of results, or <code>null</code> if there are no additional results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBehaviorModelTrainingSummariesResponse:
    out: GetBehaviorModelTrainingSummariesResponse = {}  # type: ignore[typeddict-item]
    if data.get("summaries") is not None:
        import capo_iot.types.behavior_model_training_summaries

        out["summaries"] = (
            capo_iot.types.behavior_model_training_summaries._deserialize_json(
                data["summaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
