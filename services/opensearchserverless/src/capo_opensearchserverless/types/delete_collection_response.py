"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#DeleteCollectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.delete_collection_detail


class DeleteCollectionResponse(TypedDict, closed=True):
    delete_collection_detail: NotRequired[
        "capo_opensearchserverless.types.delete_collection_detail.DeleteCollectionDetail"
    ]
    """<p>Details of the deleted collection.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DeleteCollectionResponse:
    out: DeleteCollectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("deleteCollectionDetail") is not None:
        import capo_opensearchserverless.types.delete_collection_detail

        out["delete_collection_detail"] = (
            capo_opensearchserverless.types.delete_collection_detail._deserialize_aws_json_1_0(
                data["deleteCollectionDetail"]
            )
        )
    return out
