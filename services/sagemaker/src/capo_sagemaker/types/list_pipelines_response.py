"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListPipelinesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.pipeline_summary_list


class ListPipelinesResponse(TypedDict, closed=True):
    pipeline_summaries: NotRequired[
        "capo_sagemaker.types.pipeline_summary_list.PipelineSummaryList"
    ]
    """<p>Contains a sorted list of <code>PipelineSummary</code> objects matching the specified filters. Each <code>PipelineSummary</code> consists of PipelineArn, PipelineName, ExperimentName, PipelineDescription, CreationTime, LastModifiedTime, LastRunTime, and RoleArn. This list can be empty. </p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the result of the previous <code>ListPipelines</code> request was truncated, the response includes a <code>NextToken</code>. To retrieve the next set of pipelines, use the token in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListPipelinesResponse:
    out: ListPipelinesResponse = {}  # type: ignore[typeddict-item]
    if data.get("PipelineSummaries") is not None:
        import capo_sagemaker.types.pipeline_summary_list

        out["pipeline_summaries"] = (
            capo_sagemaker.types.pipeline_summary_list._deserialize_aws_json_1_1(
                data["PipelineSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
