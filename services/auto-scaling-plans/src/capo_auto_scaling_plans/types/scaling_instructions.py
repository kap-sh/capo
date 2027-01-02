"""Generated from Smithy shape ``com.amazonaws.autoscalingplans#ScalingInstructions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auto_scaling_plans.types.scaling_instruction

ScalingInstructions: TypeAlias = list[
    "capo_auto_scaling_plans.types.scaling_instruction.ScalingInstruction"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ScalingInstructions) -> list:
    import capo_auto_scaling_plans.types.scaling_instruction

    out: list = []
    for item in value:
        out.append(
            capo_auto_scaling_plans.types.scaling_instruction._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ScalingInstructions:
    import capo_auto_scaling_plans.types.scaling_instruction

    out: ScalingInstructions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_auto_scaling_plans.types.scaling_instruction._deserialize_aws_json_1_1(
                item
            )
        )
    return out
