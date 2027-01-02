"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListModelCardExportJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_card_export_job_summary_list
    import capo_sagemaker.types.next_token


class ListModelCardExportJobsResponse(TypedDict, closed=True):
    model_card_export_job_summaries: NotRequired[
        "capo_sagemaker.types.model_card_export_job_summary_list.ModelCardExportJobSummaryList"
    ]
    """<p>The summaries of the listed model card export jobs.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker returns this token. To retrieve the next set of model card export jobs, use it in the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListModelCardExportJobsResponse:
    out: ListModelCardExportJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelCardExportJobSummaries") is not None:
        import capo_sagemaker.types.model_card_export_job_summary_list

        out["model_card_export_job_summaries"] = (
            capo_sagemaker.types.model_card_export_job_summary_list._deserialize_aws_json_1_1(
                data["ModelCardExportJobSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
