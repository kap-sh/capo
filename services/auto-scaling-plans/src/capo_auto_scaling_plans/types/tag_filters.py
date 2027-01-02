"""Generated from Smithy shape ``com.amazonaws.autoscalingplans#TagFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auto_scaling_plans.types.tag_filter

TagFilters: TypeAlias = list["capo_auto_scaling_plans.types.tag_filter.TagFilter"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagFilters) -> list:
    import capo_auto_scaling_plans.types.tag_filter

    out: list = []
    for item in value:
        out.append(
            capo_auto_scaling_plans.types.tag_filter._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> TagFilters:
    import capo_auto_scaling_plans.types.tag_filter

    out: TagFilters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_auto_scaling_plans.types.tag_filter._deserialize_aws_json_1_1(item)
        )
    return out
