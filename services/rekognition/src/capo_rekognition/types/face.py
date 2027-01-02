"""Generated from Smithy shape ``com.amazonaws.rekognition#Face``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.bounding_box
    import capo_rekognition.types.external_image_id
    import capo_rekognition.types.face_id
    import capo_rekognition.types.image_id
    import capo_rekognition.types.index_faces_model_version
    import capo_rekognition.types.percent
    import capo_rekognition.types.user_id


class Face(TypedDict, closed=True):
    face_id: NotRequired["capo_rekognition.types.face_id.FaceId"]
    """<p>Unique identifier that Amazon Rekognition assigns to the face.</p>"""
    bounding_box: NotRequired["capo_rekognition.types.bounding_box.BoundingBox"]
    """<p>Bounding box of the face.</p>"""
    image_id: NotRequired["capo_rekognition.types.image_id.ImageId"]
    """<p>Unique identifier that Amazon Rekognition assigns to the input image.</p>"""
    external_image_id: NotRequired[
        "capo_rekognition.types.external_image_id.ExternalImageId"
    ]
    """<p>Identifier that you assign to all the faces in the input image.</p>"""
    confidence: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>Confidence level that the bounding box contains a face (and not a different object such as a tree).</p>"""
    index_faces_model_version: NotRequired[
        "capo_rekognition.types.index_faces_model_version.IndexFacesModelVersion"
    ]
    """<p> The version of the face detect and storage model that was used when indexing the face vector. </p>"""
    user_id: NotRequired["capo_rekognition.types.user_id.UserId"]
    """<p>Unique identifier assigned to the user.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Face:
    out: Face = {}  # type: ignore[typeddict-item]
    if data.get("FaceId") is not None:
        out["face_id"] = data["FaceId"]
    if data.get("BoundingBox") is not None:
        import capo_rekognition.types.bounding_box

        out["bounding_box"] = (
            capo_rekognition.types.bounding_box._deserialize_aws_json_1_1(
                data["BoundingBox"]
            )
        )
    if data.get("ImageId") is not None:
        out["image_id"] = data["ImageId"]
    if data.get("ExternalImageId") is not None:
        out["external_image_id"] = data["ExternalImageId"]
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
    if data.get("IndexFacesModelVersion") is not None:
        out["index_faces_model_version"] = data["IndexFacesModelVersion"]
    if data.get("UserId") is not None:
        out["user_id"] = data["UserId"]
    return out
