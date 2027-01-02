"""Generated from Smithy shape ``com.amazonaws.sagemakera2iruntime#ListHumanLoopsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_a2i_runtime.types.human_loop_summaries
    import capo_sagemaker_a2i_runtime.types.next_token


class ListHumanLoopsResponse(TypedDict, closed=True):
    human_loop_summaries: NotRequired[
        "capo_sagemaker_a2i_runtime.types.human_loop_summaries.HumanLoopSummaries"
    ]
    """<p>An array of objects that contain information about the human loops.</p>"""
    next_token: NotRequired["capo_sagemaker_a2i_runtime.types.next_token.NextToken"]
    """<p>A token to display the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListHumanLoopsResponse:
    out: ListHumanLoopsResponse = {}  # type: ignore[typeddict-item]
    if data.get("HumanLoopSummaries") is not None:
        import capo_sagemaker_a2i_runtime.types.human_loop_summaries

        out["human_loop_summaries"] = (
            capo_sagemaker_a2i_runtime.types.human_loop_summaries._deserialize_json(
                data["HumanLoopSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
