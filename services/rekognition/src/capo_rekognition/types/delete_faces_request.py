"""Generated from Smithy shape ``com.amazonaws.rekognition#DeleteFacesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.collection_id
    import capo_rekognition.types.face_id_list


class DeleteFacesRequest(TypedDict, closed=True):
    collection_id: "capo_rekognition.types.collection_id.CollectionId"
    """<p>Collection from which to remove the specific faces.</p>"""
    face_ids: "capo_rekognition.types.face_id_list.FaceIdList"
    """<p>An array of face IDs to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteFacesRequest) -> dict:
    out: dict = {}
    out["CollectionId"] = value["collection_id"]
    import capo_rekognition.types.face_id_list

    out["FaceIds"] = capo_rekognition.types.face_id_list._serialize_aws_json_1_1(
        value["face_ids"]
    )
    return out
