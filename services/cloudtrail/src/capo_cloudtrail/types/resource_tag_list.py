"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ResourceTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.resource_tag

ResourceTagList: TypeAlias = list["capo_cloudtrail.types.resource_tag.ResourceTag"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceTagList:
    import capo_cloudtrail.types.resource_tag

    out: ResourceTagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudtrail.types.resource_tag._deserialize_aws_json_1_1(item))
    return out
