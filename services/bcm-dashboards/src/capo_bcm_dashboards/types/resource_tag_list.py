"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#ResourceTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_dashboards.types.resource_tag

ResourceTagList: TypeAlias = list["capo_bcm_dashboards.types.resource_tag.ResourceTag"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ResourceTagList) -> list:
    import capo_bcm_dashboards.types.resource_tag

    out: list = []
    for item in value:
        out.append(capo_bcm_dashboards.types.resource_tag._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> ResourceTagList:
    import capo_bcm_dashboards.types.resource_tag

    out: ResourceTagList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_dashboards.types.resource_tag._deserialize_aws_json_1_0(item)
        )
    return out
