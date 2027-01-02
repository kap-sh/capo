"""Generated from Smithy shape ``com.amazonaws.rekognition#HumanLoopActivationReasons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.human_loop_activation_reason

HumanLoopActivationReasons: TypeAlias = list[
    "capo_rekognition.types.human_loop_activation_reason.HumanLoopActivationReason"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> HumanLoopActivationReasons:
    return [item for item in data if item is not None]
