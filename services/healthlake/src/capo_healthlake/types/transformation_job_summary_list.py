"""Generated from Smithy shape ``com.amazonaws.healthlake#TransformationJobSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_healthlake.types.transformation_job_summary

TransformationJobSummaryList: TypeAlias = list[
    "capo_healthlake.types.transformation_job_summary.TransformationJobSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> TransformationJobSummaryList:
    import capo_healthlake.types.transformation_job_summary

    out: TransformationJobSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_healthlake.types.transformation_job_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
