"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateTrainingPlanResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.training_plan_arn


class CreateTrainingPlanResponse(TypedDict, closed=True):
    training_plan_arn: NotRequired[
        "capo_sagemaker.types.training_plan_arn.TrainingPlanArn"
    ]
    """<p>The Amazon Resource Name (ARN); of the created training plan.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateTrainingPlanResponse:
    out: CreateTrainingPlanResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrainingPlanArn") is not None:
        out["training_plan_arn"] = data["TrainingPlanArn"]
    return out
