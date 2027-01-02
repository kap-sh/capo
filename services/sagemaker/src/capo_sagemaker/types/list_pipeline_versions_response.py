"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListPipelineVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.pipeline_version_summary_list


class ListPipelineVersionsResponse(TypedDict, closed=True):
    pipeline_version_summaries: NotRequired[
        "capo_sagemaker.types.pipeline_version_summary_list.PipelineVersionSummaryList"
    ]
    """<p>Contains a sorted list of pipeline version summary objects matching the specified filters. Each version summary includes the pipeline version ID, the creation date, and the last pipeline execution created from that version. This list can be empty.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the result of the previous <code>ListPipelineVersions</code> request was truncated, the response includes a <code>NextToken</code>. To retrieve the next set of pipeline versions, use this token in your next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListPipelineVersionsResponse:
    out: ListPipelineVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("PipelineVersionSummaries") is not None:
        import capo_sagemaker.types.pipeline_version_summary_list

        out["pipeline_version_summaries"] = (
            capo_sagemaker.types.pipeline_version_summary_list._deserialize_aws_json_1_1(
                data["PipelineVersionSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
