"""Generated from Smithy shape ``com.amazonaws.sagemaker#HyperParameterTuningJobCompletionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.integer
    import capo_sagemaker.types.timestamp


class HyperParameterTuningJobCompletionDetails(TypedDict, closed=True):
    number_of_training_jobs_objective_not_improving: NotRequired[
        "capo_sagemaker.types.integer.Integer"
    ]
    """<p>The number of training jobs launched by a tuning job that are not improving (1% or less) as measured by model performance evaluated against an objective function.</p>"""
    convergence_detected_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time in timestamp format that AMT detected model convergence, as defined by a lack of significant improvement over time based on criteria developed over a wide range of diverse benchmarking tests.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> HyperParameterTuningJobCompletionDetails:
    out: HyperParameterTuningJobCompletionDetails = {}  # type: ignore[typeddict-item]
    if data.get("NumberOfTrainingJobsObjectiveNotImproving") is not None:
        out["number_of_training_jobs_objective_not_improving"] = data[
            "NumberOfTrainingJobsObjectiveNotImproving"
        ]
    if data.get("ConvergenceDetectedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["convergence_detected_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["ConvergenceDetectedTime"]
            )
        )
    return out
