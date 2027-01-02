"""Generated from Smithy shape ``com.amazonaws.costexplorer#ResourceTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.resource_type

ResourceTypes: TypeAlias = list["capo_cost_explorer.types.resource_type.ResourceType"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResourceTypes:
    return [item for item in data if item is not None]
