"""Generated from Smithy shape ``com.amazonaws.cloudtrail#TrailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.trail

TrailList: TypeAlias = list["capo_cloudtrail.types.trail.Trail"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TrailList:
    import capo_cloudtrail.types.trail

    out: TrailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudtrail.types.trail._deserialize_aws_json_1_1(item))
    return out
