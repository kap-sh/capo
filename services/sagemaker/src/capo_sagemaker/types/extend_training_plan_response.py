"""Generated from Smithy shape ``com.amazonaws.sagemaker#ExtendTrainingPlanResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.training_plan_extensions


class ExtendTrainingPlanResponse(TypedDict, closed=True):
    training_plan_extensions: NotRequired[
        "capo_sagemaker.types.training_plan_extensions.TrainingPlanExtensions"
    ]
    """<p>The list of extensions for the training plan, including the newly created extension.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExtendTrainingPlanResponse:
    out: ExtendTrainingPlanResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrainingPlanExtensions") is not None:
        import capo_sagemaker.types.training_plan_extensions

        out["training_plan_extensions"] = (
            capo_sagemaker.types.training_plan_extensions._deserialize_aws_json_1_1(
                data["TrainingPlanExtensions"]
            )
        )
    return out
