"""Generated from Smithy shape ``com.amazonaws.storagegateway#VolumeRecoveryPointInfos``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.volume_recovery_point_info

VolumeRecoveryPointInfos: TypeAlias = list[
    "capo_storage_gateway.types.volume_recovery_point_info.VolumeRecoveryPointInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> VolumeRecoveryPointInfos:
    import capo_storage_gateway.types.volume_recovery_point_info

    out: VolumeRecoveryPointInfos = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_storage_gateway.types.volume_recovery_point_info._deserialize_aws_json_1_1(
                item
            )
        )
    return out
