"""Generated from Smithy shape ``com.amazonaws.sagemaker#LabelingJobForWorkteamSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.labeling_job_for_workteam_summary

LabelingJobForWorkteamSummaryList: TypeAlias = list[
    "capo_sagemaker.types.labeling_job_for_workteam_summary.LabelingJobForWorkteamSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LabelingJobForWorkteamSummaryList:
    import capo_sagemaker.types.labeling_job_for_workteam_summary

    out: LabelingJobForWorkteamSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.labeling_job_for_workteam_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
