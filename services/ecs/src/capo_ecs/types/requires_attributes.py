"""Generated from Smithy shape ``com.amazonaws.ecs#RequiresAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.attribute

RequiresAttributes: TypeAlias = list["capo_ecs.types.attribute.Attribute"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RequiresAttributes:
    import capo_ecs.types.attribute

    out: RequiresAttributes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.attribute._deserialize_aws_json_1_1(item))
    return out
