"""Generated from Smithy shape ``com.amazonaws.storagegateway#VolumeInfos``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.volume_info

VolumeInfos: TypeAlias = list["capo_storage_gateway.types.volume_info.VolumeInfo"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> VolumeInfos:
    import capo_storage_gateway.types.volume_info

    out: VolumeInfos = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_storage_gateway.types.volume_info._deserialize_aws_json_1_1(item)
        )
    return out
