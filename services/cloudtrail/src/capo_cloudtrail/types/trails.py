"""Generated from Smithy shape ``com.amazonaws.cloudtrail#Trails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.trail_info

Trails: TypeAlias = list["capo_cloudtrail.types.trail_info.TrailInfo"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Trails:
    import capo_cloudtrail.types.trail_info

    out: Trails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudtrail.types.trail_info._deserialize_aws_json_1_1(item))
    return out
