"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListArtifactsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.artifact_summaries
    import capo_sagemaker.types.next_token


class ListArtifactsResponse(TypedDict, closed=True):
    artifact_summaries: NotRequired[
        "capo_sagemaker.types.artifact_summaries.ArtifactSummaries"
    ]
    """<p>A list of artifacts and their properties.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token for getting the next set of artifacts, if there are any.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListArtifactsResponse:
    out: ListArtifactsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ArtifactSummaries") is not None:
        import capo_sagemaker.types.artifact_summaries

        out["artifact_summaries"] = (
            capo_sagemaker.types.artifact_summaries._deserialize_aws_json_1_1(
                data["ArtifactSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
