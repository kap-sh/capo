"""Generated from Smithy shape ``com.amazonaws.sagemaker#Cidrs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.cidr

Cidrs: TypeAlias = list["capo_sagemaker.types.cidr.Cidr"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Cidrs) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> Cidrs:
    return [item for item in data if item is not None]
