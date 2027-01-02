"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListLabelingJobsForWorkteamResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.labeling_job_for_workteam_summary_list
    import capo_sagemaker.types.next_token


class ListLabelingJobsForWorkteamResponse(TypedDict, closed=True):
    labeling_job_summary_list: NotRequired[
        "capo_sagemaker.types.labeling_job_for_workteam_summary_list.LabelingJobForWorkteamSummaryList"
    ]
    """<p>An array of <code>LabelingJobSummary</code> objects, each describing a labeling job.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker returns this token. To retrieve the next set of labeling jobs, use it in the subsequent request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListLabelingJobsForWorkteamResponse:
    out: ListLabelingJobsForWorkteamResponse = {}  # type: ignore[typeddict-item]
    if data.get("LabelingJobSummaryList") is not None:
        import capo_sagemaker.types.labeling_job_for_workteam_summary_list

        out["labeling_job_summary_list"] = (
            capo_sagemaker.types.labeling_job_for_workteam_summary_list._deserialize_aws_json_1_1(
                data["LabelingJobSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
