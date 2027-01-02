"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#UpdateCollectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.update_collection_detail


class UpdateCollectionResponse(TypedDict, closed=True):
    update_collection_detail: NotRequired[
        "capo_opensearchserverless.types.update_collection_detail.UpdateCollectionDetail"
    ]
    """<p>Details about the updated collection.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateCollectionResponse:
    out: UpdateCollectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("updateCollectionDetail") is not None:
        import capo_opensearchserverless.types.update_collection_detail

        out["update_collection_detail"] = (
            capo_opensearchserverless.types.update_collection_detail._deserialize_aws_json_1_0(
                data["updateCollectionDetail"]
            )
        )
    return out
