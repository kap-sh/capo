"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListModelMetadataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_metadata_summaries
    import capo_sagemaker.types.next_token


class ListModelMetadataResponse(TypedDict, closed=True):
    model_metadata_summaries: NotRequired[
        "capo_sagemaker.types.model_metadata_summaries.ModelMetadataSummaries"
    ]
    """<p>A structure that holds model metadata.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token for getting the next set of recommendations, if there are any.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListModelMetadataResponse:
    out: ListModelMetadataResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelMetadataSummaries") is not None:
        import capo_sagemaker.types.model_metadata_summaries

        out["model_metadata_summaries"] = (
            capo_sagemaker.types.model_metadata_summaries._deserialize_aws_json_1_1(
                data["ModelMetadataSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
