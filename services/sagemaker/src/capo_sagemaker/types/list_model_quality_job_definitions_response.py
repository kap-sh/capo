"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListModelQualityJobDefinitionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.monitoring_job_definition_summary_list
    import capo_sagemaker.types.next_token


class ListModelQualityJobDefinitionsResponse(TypedDict, closed=True):
    job_definition_summaries: NotRequired[
        "capo_sagemaker.types.monitoring_job_definition_summary_list.MonitoringJobDefinitionSummaryList"
    ]
    """<p>A list of summaries of model quality monitoring job definitions.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon SageMaker AI returns this token. To retrieve the next set of model quality monitoring job definitions, use it in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListModelQualityJobDefinitionsResponse:
    out: ListModelQualityJobDefinitionsResponse = {}  # type: ignore[typeddict-item]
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
