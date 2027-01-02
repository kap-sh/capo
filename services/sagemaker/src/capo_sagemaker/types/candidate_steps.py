"""Generated from Smithy shape ``com.amazonaws.sagemaker#CandidateSteps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_candidate_step

CandidateSteps: TypeAlias = list[
    "capo_sagemaker.types.auto_ml_candidate_step.AutoMLCandidateStep"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CandidateSteps:
    import capo_sagemaker.types.auto_ml_candidate_step

    out: CandidateSteps = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.auto_ml_candidate_step._deserialize_aws_json_1_1(item)
        )
    return out
