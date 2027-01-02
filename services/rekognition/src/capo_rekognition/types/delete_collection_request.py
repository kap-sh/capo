"""Generated from Smithy shape ``com.amazonaws.rekognition#DeleteCollectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.collection_id


class DeleteCollectionRequest(TypedDict, closed=True):
    collection_id: "capo_rekognition.types.collection_id.CollectionId"
    """<p>ID of the collection to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteCollectionRequest) -> dict:
    out: dict = {}
    out["CollectionId"] = value["collection_id"]
    return out
