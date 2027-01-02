"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#CollectionDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.collection_detail

CollectionDetails: TypeAlias = list[
    "capo_opensearchserverless.types.collection_detail.CollectionDetail"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> CollectionDetails:
    import capo_opensearchserverless.types.collection_detail

    out: CollectionDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearchserverless.types.collection_detail._deserialize_aws_json_1_0(
                item
            )
        )
    return out
