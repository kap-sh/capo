"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.resource

ResourceList: TypeAlias = list["capo_cloudtrail.types.resource.Resource"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceList:
    import capo_cloudtrail.types.resource

    out: ResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudtrail.types.resource._deserialize_aws_json_1_1(item))
    return out
