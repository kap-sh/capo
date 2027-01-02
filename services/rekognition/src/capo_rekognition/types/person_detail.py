"""Generated from Smithy shape ``com.amazonaws.rekognition#PersonDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.bounding_box
    import capo_rekognition.types.face_detail
    import capo_rekognition.types.person_index


class PersonDetail(TypedDict, closed=True):
    index: "capo_rekognition.types.person_index.PersonIndex"
    """<p>Identifier for the person detected person within a video. Use to keep track of the person throughout the video. The identifier is not stored by Amazon Rekognition.</p>"""
    bounding_box: NotRequired["capo_rekognition.types.bounding_box.BoundingBox"]
    """<p>Bounding box around the detected person.</p>"""
    face: NotRequired["capo_rekognition.types.face_detail.FaceDetail"]
    """<p>Face details for the detected person.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PersonDetail:
    out: PersonDetail = {}  # type: ignore[typeddict-item]
    if data.get("Index") is not None:
        out["index"] = data["Index"]
    else:
        out["index"] = 0
    if data.get("BoundingBox") is not None:
        import capo_rekognition.types.bounding_box

        out["bounding_box"] = (
            capo_rekognition.types.bounding_box._deserialize_aws_json_1_1(
                data["BoundingBox"]
            )
        )
    if data.get("Face") is not None:
        import capo_rekognition.types.face_detail

        out["face"] = capo_rekognition.types.face_detail._deserialize_aws_json_1_1(
            data["Face"]
        )
    return out
