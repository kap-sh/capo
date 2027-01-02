"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#StepAdjustments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.step_adjustment

StepAdjustments: TypeAlias = list[
    "capo_application_auto_scaling.types.step_adjustment.StepAdjustment"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StepAdjustments) -> list:
    import capo_application_auto_scaling.types.step_adjustment

    out: list = []
    for item in value:
        out.append(
            capo_application_auto_scaling.types.step_adjustment._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> StepAdjustments:
    import capo_application_auto_scaling.types.step_adjustment

    out: StepAdjustments = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_auto_scaling.types.step_adjustment._deserialize_aws_json_1_1(
                item
            )
        )
    return out
