"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#CollectionGroupNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.collection_group_name

CollectionGroupNames: TypeAlias = list[
    "capo_opensearchserverless.types.collection_group_name.CollectionGroupName"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CollectionGroupNames) -> list:
    return list(value)
