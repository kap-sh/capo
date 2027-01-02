"""Generated from Smithy shape ``com.amazonaws.ecs#InferenceAccelerators``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.inference_accelerator

InferenceAccelerators: TypeAlias = list[
    "capo_ecs.types.inference_accelerator.InferenceAccelerator"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InferenceAccelerators) -> list:
    import capo_ecs.types.inference_accelerator

    out: list = []
    for item in value:
        out.append(capo_ecs.types.inference_accelerator._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> InferenceAccelerators:
    import capo_ecs.types.inference_accelerator

    out: InferenceAccelerators = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.inference_accelerator._deserialize_aws_json_1_1(item))
    return out
