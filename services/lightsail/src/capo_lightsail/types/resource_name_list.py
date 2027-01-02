"""Generated from Smithy shape ``com.amazonaws.lightsail#ResourceNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.resource_name

ResourceNameList: TypeAlias = list["capo_lightsail.types.resource_name.ResourceName"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceNameList) -> list:
    return list(value)
