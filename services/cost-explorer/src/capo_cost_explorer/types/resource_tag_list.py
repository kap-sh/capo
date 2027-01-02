"""Generated from Smithy shape ``com.amazonaws.costexplorer#ResourceTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.resource_tag

ResourceTagList: TypeAlias = list["capo_cost_explorer.types.resource_tag.ResourceTag"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceTagList) -> list:
    import capo_cost_explorer.types.resource_tag

    out: list = []
    for item in value:
        out.append(capo_cost_explorer.types.resource_tag._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ResourceTagList:
    import capo_cost_explorer.types.resource_tag

    out: ResourceTagList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.resource_tag._deserialize_aws_json_1_1(item)
        )
    return out
