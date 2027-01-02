"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#BatchGetCollectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.collection_details
    import capo_opensearchserverless.types.collection_error_details


class BatchGetCollectionResponse(TypedDict, closed=True):
    collection_details: NotRequired[
        "capo_opensearchserverless.types.collection_details.CollectionDetails"
    ]
    """<p>Details about each collection.</p>"""
    collection_error_details: NotRequired[
        "capo_opensearchserverless.types.collection_error_details.CollectionErrorDetails"
    ]
    """<p>Error information for the request.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchGetCollectionResponse:
    out: BatchGetCollectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("collectionDetails") is not None:
        import capo_opensearchserverless.types.collection_details

        out["collection_details"] = (
            capo_opensearchserverless.types.collection_details._deserialize_aws_json_1_0(
                data["collectionDetails"]
            )
        )
    if data.get("collectionErrorDetails") is not None:
        import capo_opensearchserverless.types.collection_error_details

        out["collection_error_details"] = (
            capo_opensearchserverless.types.collection_error_details._deserialize_aws_json_1_0(
                data["collectionErrorDetails"]
            )
        )
    return out
