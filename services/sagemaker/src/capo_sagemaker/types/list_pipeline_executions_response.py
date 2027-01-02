"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListPipelineExecutionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.pipeline_execution_summary_list


class ListPipelineExecutionsResponse(TypedDict, closed=True):
    pipeline_execution_summaries: NotRequired[
        "capo_sagemaker.types.pipeline_execution_summary_list.PipelineExecutionSummaryList"
    ]
    """<p>Contains a sorted list of pipeline execution summary objects matching the specified filters. Each run summary includes the Amazon Resource Name (ARN) of the pipeline execution, the run date, and the status. This list can be empty. </p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the result of the previous <code>ListPipelineExecutions</code> request was truncated, the response includes a <code>NextToken</code>. To retrieve the next set of pipeline executions, use the token in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListPipelineExecutionsResponse:
    out: ListPipelineExecutionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("PipelineExecutionSummaries") is not None:
        import capo_sagemaker.types.pipeline_execution_summary_list

        out["pipeline_execution_summaries"] = (
            capo_sagemaker.types.pipeline_execution_summary_list._deserialize_aws_json_1_1(
                data["PipelineExecutionSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
