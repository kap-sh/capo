"""Generated from Smithy shape ``com.amazonaws.sagemaker#LabelingJobSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.labeling_job_summary

LabelingJobSummaryList: TypeAlias = list[
    "capo_sagemaker.types.labeling_job_summary.LabelingJobSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LabelingJobSummaryList:
    import capo_sagemaker.types.labeling_job_summary

    out: LabelingJobSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.labeling_job_summary._deserialize_aws_json_1_1(item)
        )
    return out
