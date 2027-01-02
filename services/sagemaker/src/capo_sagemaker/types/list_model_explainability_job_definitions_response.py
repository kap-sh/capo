"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListModelExplainabilityJobDefinitionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.monitoring_job_definition_summary_list
    import capo_sagemaker.types.next_token


class ListModelExplainabilityJobDefinitionsResponse(TypedDict, closed=True):
    job_definition_summaries: NotRequired[
        "capo_sagemaker.types.monitoring_job_definition_summary_list.MonitoringJobDefinitionSummaryList"
    ]
    """<p>A JSON array in which each element is a summary for a explainability bias jobs.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>The token returned if the response is truncated. To retrieve the next set of job executions, use it in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> ListModelExplainabilityJobDefinitionsResponse:
    out: ListModelExplainabilityJobDefinitionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobDefinitionSummaries") is not None:
        import capo_sagemaker.types.monitoring_job_definition_summary_list

        out["job_definition_summaries"] = (
            capo_sagemaker.types.monitoring_job_definition_summary_list._deserialize_aws_json_1_1(
                data["JobDefinitionSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
