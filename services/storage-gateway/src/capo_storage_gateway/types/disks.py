"""Generated from Smithy shape ``com.amazonaws.storagegateway#Disks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.disk

Disks: TypeAlias = list["capo_storage_gateway.types.disk.Disk"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Disks:
    import capo_storage_gateway.types.disk

    out: Disks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_storage_gateway.types.disk._deserialize_aws_json_1_1(item))
    return out
