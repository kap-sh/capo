"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceRecommendationsJobStep``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.recommendation_job_inference_benchmark
    import capo_sagemaker.types.recommendation_job_name
    import capo_sagemaker.types.recommendation_job_status
    import capo_sagemaker.types.recommendation_step_type


class InferenceRecommendationsJobStep(TypedDict, closed=True):
    step_type: NotRequired[
        "capo_sagemaker.types.recommendation_step_type.RecommendationStepType"
    ]
    """<p>The type of the subtask.</p> <p> <code>BENCHMARK</code>: Evaluate the performance of your model on different instance types.</p>"""
    job_name: NotRequired[
        "capo_sagemaker.types.recommendation_job_name.RecommendationJobName"
    ]
    """<p>The name of the Inference Recommender job.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.recommendation_job_status.RecommendationJobStatus"
    ]
    """<p>The current status of the benchmark.</p>"""
    inference_benchmark: NotRequired[
        "capo_sagemaker.types.recommendation_job_inference_benchmark.RecommendationJobInferenceBenchmark"
    ]
    """<p>The details for a specific benchmark.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InferenceRecommendationsJobStep:
    out: InferenceRecommendationsJobStep = {}  # type: ignore[typeddict-item]
    if data.get("StepType") is not None:
        import capo_sagemaker.types.recommendation_step_type

        out["step_type"] = (
            capo_sagemaker.types.recommendation_step_type._deserialize_aws_json_1_1(
                data["StepType"]
            )
        )
    if data.get("JobName") is not None:
        out["job_name"] = data["JobName"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.recommendation_job_status

        out["status"] = (
            capo_sagemaker.types.recommendation_job_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("InferenceBenchmark") is not None:
        import capo_sagemaker.types.recommendation_job_inference_benchmark

        out["inference_benchmark"] = (
            capo_sagemaker.types.recommendation_job_inference_benchmark._deserialize_aws_json_1_1(
                data["InferenceBenchmark"]
            )
        )
    return out
