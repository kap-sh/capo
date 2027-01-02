"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#ResourceFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.resource

ResourceFilter: TypeAlias = list["capo_opensearchserverless.types.resource.Resource"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ResourceFilter) -> list:
    return list(value)
