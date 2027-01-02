"""Generated from Smithy shape ``com.amazonaws.sagemaker#ImageClassificationJobConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_job_completion_criteria


class ImageClassificationJobConfig(TypedDict, closed=True):
    completion_criteria: NotRequired[
        "capo_sagemaker.types.auto_ml_job_completion_criteria.AutoMLJobCompletionCriteria"
    ]
    """<p>How long a job is allowed to run, or how many candidates a job is allowed to generate.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImageClassificationJobConfig) -> dict:
    out: dict = {}
    if "completion_criteria" in value:
        import capo_sagemaker.types.auto_ml_job_completion_criteria

        out["CompletionCriteria"] = (
            capo_sagemaker.types.auto_ml_job_completion_criteria._serialize_aws_json_1_1(
                value["completion_criteria"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ImageClassificationJobConfig:
    out: ImageClassificationJobConfig = {}  # type: ignore[typeddict-item]
    if data.get("CompletionCriteria") is not None:
        import capo_sagemaker.types.auto_ml_job_completion_criteria

        out["completion_criteria"] = (
            capo_sagemaker.types.auto_ml_job_completion_criteria._deserialize_aws_json_1_1(
                data["CompletionCriteria"]
            )
        )
    return out
