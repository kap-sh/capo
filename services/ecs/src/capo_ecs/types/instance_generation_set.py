"""Generated from Smithy shape ``com.amazonaws.ecs#InstanceGenerationSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.instance_generation

InstanceGenerationSet: TypeAlias = list[
    "capo_ecs.types.instance_generation.InstanceGeneration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstanceGenerationSet) -> list:
    import capo_ecs.types.instance_generation

    out: list = []
    for item in value:
        out.append(capo_ecs.types.instance_generation._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> InstanceGenerationSet:
    import capo_ecs.types.instance_generation

    out: InstanceGenerationSet = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.instance_generation._deserialize_aws_json_1_1(item))
    return out
