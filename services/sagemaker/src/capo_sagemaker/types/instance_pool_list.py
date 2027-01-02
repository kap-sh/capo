"""Generated from Smithy shape ``com.amazonaws.sagemaker#InstancePoolList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.instance_pool

InstancePoolList: TypeAlias = list["capo_sagemaker.types.instance_pool.InstancePool"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstancePoolList) -> list:
    import capo_sagemaker.types.instance_pool

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.instance_pool._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> InstancePoolList:
    import capo_sagemaker.types.instance_pool

    out: InstancePoolList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.instance_pool._deserialize_aws_json_1_1(item))
    return out
