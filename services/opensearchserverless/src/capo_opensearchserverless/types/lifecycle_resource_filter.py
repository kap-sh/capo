"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#LifecycleResourceFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.lifecycle_resource

LifecycleResourceFilter: TypeAlias = list[
    "capo_opensearchserverless.types.lifecycle_resource.LifecycleResource"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LifecycleResourceFilter) -> list:
    return list(value)
