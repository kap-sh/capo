"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#BatchGetCollectionGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.collection_group_details
    import capo_opensearchserverless.types.collection_group_error_details


class BatchGetCollectionGroupResponse(TypedDict, closed=True):
    collection_group_details: NotRequired[
        "capo_opensearchserverless.types.collection_group_details.CollectionGroupDetails"
    ]
    """<p>Details about each collection group.</p>"""
    collection_group_error_details: NotRequired[
        "capo_opensearchserverless.types.collection_group_error_details.CollectionGroupErrorDetails"
    ]
    """<p>Error information for the request.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchGetCollectionGroupResponse:
    out: BatchGetCollectionGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("collectionGroupDetails") is not None:
        import capo_opensearchserverless.types.collection_group_details

        out["collection_group_details"] = (
            capo_opensearchserverless.types.collection_group_details._deserialize_aws_json_1_0(
                data["collectionGroupDetails"]
            )
        )
    if data.get("collectionGroupErrorDetails") is not None:
        import capo_opensearchserverless.types.collection_group_error_details

        out["collection_group_error_details"] = (
            capo_opensearchserverless.types.collection_group_error_details._deserialize_aws_json_1_0(
                data["collectionGroupErrorDetails"]
            )
        )
    return out
