"""Generated from Smithy shape ``com.amazonaws.configservice#GroupedResourceCountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.grouped_resource_count

GroupedResourceCountList: TypeAlias = list[
    "capo_config_service.types.grouped_resource_count.GroupedResourceCount"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GroupedResourceCountList:
    import capo_config_service.types.grouped_resource_count

    out: GroupedResourceCountList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.grouped_resource_count._deserialize_aws_json_1_1(
                item
            )
        )
    return out
