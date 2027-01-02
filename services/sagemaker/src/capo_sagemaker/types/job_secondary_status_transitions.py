"""Generated from Smithy shape ``com.amazonaws.sagemaker#JobSecondaryStatusTransitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.job_secondary_status_transition

JobSecondaryStatusTransitions: TypeAlias = list[
    "capo_sagemaker.types.job_secondary_status_transition.JobSecondaryStatusTransition"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> JobSecondaryStatusTransitions:
    import capo_sagemaker.types.job_secondary_status_transition

    out: JobSecondaryStatusTransitions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.job_secondary_status_transition._deserialize_aws_json_1_1(
                item
            )
        )
    return out
