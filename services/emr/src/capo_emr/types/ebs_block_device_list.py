"""Generated from Smithy shape ``com.amazonaws.emr#EbsBlockDeviceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.ebs_block_device

EbsBlockDeviceList: TypeAlias = list["capo_emr.types.ebs_block_device.EbsBlockDevice"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EbsBlockDeviceList:
    import capo_emr.types.ebs_block_device

    out: EbsBlockDeviceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.ebs_block_device._deserialize_aws_json_1_1(item))
    return out
