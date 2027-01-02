"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#CreateCollectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.create_collection_detail


class CreateCollectionResponse(TypedDict, closed=True):
    create_collection_detail: NotRequired[
        "capo_opensearchserverless.types.create_collection_detail.CreateCollectionDetail"
    ]
    """<p>Details about the collection.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateCollectionResponse:
    out: CreateCollectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("createCollectionDetail") is not None:
        import capo_opensearchserverless.types.create_collection_detail

        out["create_collection_detail"] = (
            capo_opensearchserverless.types.create_collection_detail._deserialize_aws_json_1_0(
                data["createCollectionDetail"]
            )
        )
    return out
