"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#CollectionGroupDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.collection_group_detail

CollectionGroupDetails: TypeAlias = list[
    "capo_opensearchserverless.types.collection_group_detail.CollectionGroupDetail"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> CollectionGroupDetails:
    import capo_opensearchserverless.types.collection_group_detail

    out: CollectionGroupDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearchserverless.types.collection_group_detail._deserialize_aws_json_1_0(
                item
            )
        )
    return out
