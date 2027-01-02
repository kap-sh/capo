"""Generated from Smithy shape ``com.amazonaws.inspector#ResourceGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.resource_group

ResourceGroupList: TypeAlias = list["capo_inspector.types.resource_group.ResourceGroup"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceGroupList:
    import capo_inspector.types.resource_group

    out: ResourceGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector.types.resource_group._deserialize_aws_json_1_1(item))
    return out
