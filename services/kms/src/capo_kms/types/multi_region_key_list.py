"""Generated from Smithy shape ``com.amazonaws.kms#MultiRegionKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kms.types.multi_region_key

MultiRegionKeyList: TypeAlias = list["capo_kms.types.multi_region_key.MultiRegionKey"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MultiRegionKeyList:
    import capo_kms.types.multi_region_key

    out: MultiRegionKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kms.types.multi_region_key._deserialize_aws_json_1_1(item))
    return out
