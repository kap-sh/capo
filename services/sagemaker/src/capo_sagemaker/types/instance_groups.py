"""Generated from Smithy shape ``com.amazonaws.sagemaker#InstanceGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.instance_group

InstanceGroups: TypeAlias = list["capo_sagemaker.types.instance_group.InstanceGroup"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstanceGroups) -> list:
    import capo_sagemaker.types.instance_group

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.instance_group._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> InstanceGroups:
    import capo_sagemaker.types.instance_group

    out: InstanceGroups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.instance_group._deserialize_aws_json_1_1(item))
    return out
