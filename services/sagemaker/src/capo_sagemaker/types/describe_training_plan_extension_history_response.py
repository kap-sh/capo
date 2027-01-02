"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeTrainingPlanExtensionHistoryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.training_plan_extensions


class DescribeTrainingPlanExtensionHistoryResponse(TypedDict, closed=True):
    training_plan_extensions: NotRequired[
        "capo_sagemaker.types.training_plan_extensions.TrainingPlanExtensions"
    ]
    """<p>A list of extensions for the specified training plan.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token to continue pagination if more results are available.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeTrainingPlanExtensionHistoryResponse:
    out: DescribeTrainingPlanExtensionHistoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("TrainingPlanExtensions") is not None:
        import capo_sagemaker.types.training_plan_extensions

        out["training_plan_extensions"] = (
            capo_sagemaker.types.training_plan_extensions._deserialize_aws_json_1_1(
                data["TrainingPlanExtensions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
