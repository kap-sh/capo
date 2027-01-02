"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrainingPlanExtensionOfferings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.training_plan_extension_offering

TrainingPlanExtensionOfferings: TypeAlias = list[
    "capo_sagemaker.types.training_plan_extension_offering.TrainingPlanExtensionOffering"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TrainingPlanExtensionOfferings:
    import capo_sagemaker.types.training_plan_extension_offering

    out: TrainingPlanExtensionOfferings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.training_plan_extension_offering._deserialize_aws_json_1_1(
                item
            )
        )
    return out
