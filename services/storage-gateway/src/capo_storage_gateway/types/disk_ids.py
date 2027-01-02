"""Generated from Smithy shape ``com.amazonaws.storagegateway#DiskIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.disk_id

DiskIds: TypeAlias = list["capo_storage_gateway.types.disk_id.DiskId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DiskIds) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> DiskIds:
    return [item for item in data if item is not None]
