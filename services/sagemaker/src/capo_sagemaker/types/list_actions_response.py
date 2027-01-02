"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListActionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.action_summaries
    import capo_sagemaker.types.next_token


class ListActionsResponse(TypedDict, closed=True):
    action_summaries: NotRequired[
        "capo_sagemaker.types.action_summaries.ActionSummaries"
    ]
    """<p>A list of actions and their properties.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token for getting the next set of actions, if there are any.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListActionsResponse:
    out: ListActionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ActionSummaries") is not None:
        import capo_sagemaker.types.action_summaries

        out["action_summaries"] = (
            capo_sagemaker.types.action_summaries._deserialize_aws_json_1_1(
                data["ActionSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
