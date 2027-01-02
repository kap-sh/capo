"""Generated from Smithy shape ``com.amazonaws.ecs#CompatibilityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecs.types.compatibility

CompatibilityList: TypeAlias = list["capo_ecs.types.compatibility.Compatibility"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CompatibilityList) -> list:
    import capo_ecs.types.compatibility

    out: list = []
    for item in value:
        out.append(capo_ecs.types.compatibility._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> CompatibilityList:
    import capo_ecs.types.compatibility

    out: CompatibilityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecs.types.compatibility._deserialize_aws_json_1_1(item))
    return out
