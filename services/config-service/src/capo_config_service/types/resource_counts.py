"""Generated from Smithy shape ``com.amazonaws.configservice#ResourceCounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.resource_count

ResourceCounts: TypeAlias = list[
    "capo_config_service.types.resource_count.ResourceCount"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceCounts:
    import capo_config_service.types.resource_count

    out: ResourceCounts = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.resource_count._deserialize_aws_json_1_1(item)
        )
    return out
