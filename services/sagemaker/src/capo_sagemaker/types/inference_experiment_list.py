"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceExperimentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_experiment_summary

InferenceExperimentList: TypeAlias = list[
    "capo_sagemaker.types.inference_experiment_summary.InferenceExperimentSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InferenceExperimentList:
    import capo_sagemaker.types.inference_experiment_summary

    out: InferenceExperimentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.inference_experiment_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
