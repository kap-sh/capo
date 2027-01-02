"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListContextsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.context_summaries
    import capo_sagemaker.types.next_token


class ListContextsResponse(TypedDict, closed=True):
    context_summaries: NotRequired[
        "capo_sagemaker.types.context_summaries.ContextSummaries"
    ]
    """<p>A list of contexts and their properties.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token for getting the next set of contexts, if there are any.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListContextsResponse:
    out: ListContextsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContextSummaries") is not None:
        import capo_sagemaker.types.context_summaries

        out["context_summaries"] = (
            capo_sagemaker.types.context_summaries._deserialize_aws_json_1_1(
                data["ContextSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
