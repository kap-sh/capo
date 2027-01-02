"""Generated from Smithy shape ``com.amazonaws.storagegateway#StorediSCSIVolumes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.storedi_scsi_volume

StorediSCSIVolumes: TypeAlias = list[
    "capo_storage_gateway.types.storedi_scsi_volume.StorediSCSIVolume"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StorediSCSIVolumes:
    import capo_storage_gateway.types.storedi_scsi_volume

    out: StorediSCSIVolumes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_storage_gateway.types.storedi_scsi_volume._deserialize_aws_json_1_1(
                item
            )
        )
    return out
