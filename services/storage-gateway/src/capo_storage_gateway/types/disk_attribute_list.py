"""Generated from Smithy shape ``com.amazonaws.storagegateway#DiskAttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.disk_attribute

DiskAttributeList: TypeAlias = list[
    "capo_storage_gateway.types.disk_attribute.DiskAttribute"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DiskAttributeList:
    return [item for item in data if item is not None]
