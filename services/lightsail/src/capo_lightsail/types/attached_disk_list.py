"""Generated from Smithy shape ``com.amazonaws.lightsail#AttachedDiskList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.attached_disk

AttachedDiskList: TypeAlias = list["capo_lightsail.types.attached_disk.AttachedDisk"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AttachedDiskList:
    import capo_lightsail.types.attached_disk

    out: AttachedDiskList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.attached_disk._deserialize_aws_json_1_1(item))
    return out
