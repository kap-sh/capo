"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListModelMonitorExecutionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_monitor_execution_summary_list
    import capo_sagemaker.types.next_token


class ListModelMonitorExecutionsResponse(TypedDict, closed=True):
    model_monitor_execution_summaries: NotRequired[
        "capo_sagemaker.types.model_monitor_execution_summary_list.ModelMonitorExecutionSummaryList"
    ]
    """<p>A list of summaries of the executions.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker AI returns this token. To get the next set of results, use it in your next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListModelMonitorExecutionsResponse:
    out: ListModelMonitorExecutionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelMonitorExecutionSummaries") is not None:
        import capo_sagemaker.types.model_monitor_execution_summary_list

        out["model_monitor_execution_summaries"] = (
            capo_sagemaker.types.model_monitor_execution_summary_list._deserialize_aws_json_1_1(
                data["ModelMonitorExecutionSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
