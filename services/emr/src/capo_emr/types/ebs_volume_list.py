"""Generated from Smithy shape ``com.amazonaws.emr#EbsVolumeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.ebs_volume

EbsVolumeList: TypeAlias = list["capo_emr.types.ebs_volume.EbsVolume"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EbsVolumeList:
    import capo_emr.types.ebs_volume

    out: EbsVolumeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.ebs_volume._deserialize_aws_json_1_1(item))
    return out
