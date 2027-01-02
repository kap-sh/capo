"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrainingPlanOfferings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.training_plan_offering

TrainingPlanOfferings: TypeAlias = list[
    "capo_sagemaker.types.training_plan_offering.TrainingPlanOffering"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TrainingPlanOfferings:
    import capo_sagemaker.types.training_plan_offering

    out: TrainingPlanOfferings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.training_plan_offering._deserialize_aws_json_1_1(item)
        )
    return out
