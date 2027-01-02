"""Generated from Smithy shape ``com.amazonaws.rekognition#CreateCollectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.string
    import capo_rekognition.types.u_integer


class CreateCollectionResponse(TypedDict, closed=True):
    status_code: NotRequired["capo_rekognition.types.u_integer.UInteger"]
    """<p>HTTP status code indicating the result of the operation.</p>"""
    collection_arn: NotRequired["capo_rekognition.types.string.String"]
    """<p>Amazon Resource Name (ARN) of the collection. You can use this to manage permissions on your resources. </p>"""
    face_model_version: NotRequired["capo_rekognition.types.string.String"]
    """<p>Version number of the face detection model associated with the collection you are creating.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateCollectionResponse:
    out: CreateCollectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("StatusCode") is not None:
        out["status_code"] = data["StatusCode"]
    if data.get("CollectionArn") is not None:
        out["collection_arn"] = data["CollectionArn"]
    if data.get("FaceModelVersion") is not None:
        out["face_model_version"] = data["FaceModelVersion"]
    return out
