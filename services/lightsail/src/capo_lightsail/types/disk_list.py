"""Generated from Smithy shape ``com.amazonaws.lightsail#DiskList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.disk

DiskList: TypeAlias = list["capo_lightsail.types.disk.Disk"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DiskList:
    import capo_lightsail.types.disk

    out: DiskList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.disk._deserialize_aws_json_1_1(item))
    return out
