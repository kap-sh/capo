"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#CollectionErrorDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.collection_error_detail

CollectionErrorDetails: TypeAlias = list[
    "capo_opensearchserverless.types.collection_error_detail.CollectionErrorDetail"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> CollectionErrorDetails:
    import capo_opensearchserverless.types.collection_error_detail

    out: CollectionErrorDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearchserverless.types.collection_error_detail._deserialize_aws_json_1_0(
                item
            )
        )
    return out
