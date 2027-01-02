"""Generated from Smithy shape ``com.amazonaws.sagemaker#AutoMLCandidates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_candidate

AutoMLCandidates: TypeAlias = list[
    "capo_sagemaker.types.auto_ml_candidate.AutoMLCandidate"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AutoMLCandidates:
    import capo_sagemaker.types.auto_ml_candidate

    out: AutoMLCandidates = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.auto_ml_candidate._deserialize_aws_json_1_1(item)
        )
    return out
