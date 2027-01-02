"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateHyperParameterTuningJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.hyper_parameter_tuning_job_arn


class CreateHyperParameterTuningJobResponse(TypedDict, closed=True):
    hyper_parameter_tuning_job_arn: NotRequired[
        "capo_sagemaker.types.hyper_parameter_tuning_job_arn.HyperParameterTuningJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the tuning job. SageMaker assigns an ARN to a hyperparameter tuning job when you create it.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateHyperParameterTuningJobResponse:
    out: CreateHyperParameterTuningJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("HyperParameterTuningJobArn") is not None:
        out["hyper_parameter_tuning_job_arn"] = data["HyperParameterTuningJobArn"]
    return out
