"""Generated from Smithy shape ``com.amazonaws.sagemaker#HiddenInstanceTypesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.app_instance_type

HiddenInstanceTypesList: TypeAlias = list[
    "capo_sagemaker.types.app_instance_type.AppInstanceType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HiddenInstanceTypesList) -> list:
    import capo_sagemaker.types.app_instance_type

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.app_instance_type._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> HiddenInstanceTypesList:
    import capo_sagemaker.types.app_instance_type

    out: HiddenInstanceTypesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.app_instance_type._deserialize_aws_json_1_1(item)
        )
    return out
