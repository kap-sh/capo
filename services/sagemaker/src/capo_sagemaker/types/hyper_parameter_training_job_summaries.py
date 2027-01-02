"""Generated from Smithy shape ``com.amazonaws.sagemaker#HyperParameterTrainingJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.hyper_parameter_training_job_summary

HyperParameterTrainingJobSummaries: TypeAlias = list[
    "capo_sagemaker.types.hyper_parameter_training_job_summary.HyperParameterTrainingJobSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> HyperParameterTrainingJobSummaries:
    import capo_sagemaker.types.hyper_parameter_training_job_summary

    out: HyperParameterTrainingJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.hyper_parameter_training_job_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
