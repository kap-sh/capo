"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#CollectionGroupErrorDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.collection_group_error_detail

CollectionGroupErrorDetails: TypeAlias = list[
    "capo_opensearchserverless.types.collection_group_error_detail.CollectionGroupErrorDetail"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> CollectionGroupErrorDetails:
    import capo_opensearchserverless.types.collection_group_error_detail

    out: CollectionGroupErrorDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearchserverless.types.collection_group_error_detail._deserialize_aws_json_1_0(
                item
            )
        )
    return out
