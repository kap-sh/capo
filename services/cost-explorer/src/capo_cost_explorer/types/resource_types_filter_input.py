"""Generated from Smithy shape ``com.amazonaws.costexplorer#ResourceTypesFilterInput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.resource_type

ResourceTypesFilterInput: TypeAlias = list[
    "capo_cost_explorer.types.resource_type.ResourceType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceTypesFilterInput) -> list:
    return list(value)
