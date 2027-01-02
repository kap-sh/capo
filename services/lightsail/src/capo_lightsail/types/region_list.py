"""Generated from Smithy shape ``com.amazonaws.lightsail#RegionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.region

RegionList: TypeAlias = list["capo_lightsail.types.region.Region"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RegionList:
    import capo_lightsail.types.region

    out: RegionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.region._deserialize_aws_json_1_1(item))
    return out
