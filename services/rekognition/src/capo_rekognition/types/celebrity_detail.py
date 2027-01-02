"""Generated from Smithy shape ``com.amazonaws.rekognition#CelebrityDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.bounding_box
    import capo_rekognition.types.face_detail
    import capo_rekognition.types.known_gender
    import capo_rekognition.types.percent
    import capo_rekognition.types.rekognition_unique_id
    import capo_rekognition.types.string
    import capo_rekognition.types.urls


class CelebrityDetail(TypedDict, closed=True):
    urls: NotRequired["capo_rekognition.types.urls.Urls"]
    """<p>An array of URLs pointing to additional celebrity information. </p>"""
    name: NotRequired["capo_rekognition.types.string.String"]
    """<p>The name of the celebrity.</p>"""
    id: NotRequired["capo_rekognition.types.rekognition_unique_id.RekognitionUniqueId"]
    """<p>The unique identifier for the celebrity. </p>"""
    confidence: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>The confidence, in percentage, that Amazon Rekognition has that the recognized face is the celebrity. </p>"""
    bounding_box: NotRequired["capo_rekognition.types.bounding_box.BoundingBox"]
    """<p>Bounding box around the body of a celebrity.</p>"""
    face: NotRequired["capo_rekognition.types.face_detail.FaceDetail"]
    """<p>Face details for the recognized celebrity.</p>"""
    known_gender: NotRequired["capo_rekognition.types.known_gender.KnownGender"]
    """<p>Retrieves the known gender for the celebrity.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CelebrityDetail:
    out: CelebrityDetail = {}  # type: ignore[typeddict-item]
    if data.get("Urls") is not None:
        import capo_rekognition.types.urls

        out["urls"] = capo_rekognition.types.urls._deserialize_aws_json_1_1(
            data["Urls"]
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Confidence") is not None:
        out["confidence"] = float(data["Confidence"])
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
    if data.get("KnownGender") is not None:
        import capo_rekognition.types.known_gender

        out["known_gender"] = (
            capo_rekognition.types.known_gender._deserialize_aws_json_1_1(
                data["KnownGender"]
            )
        )
    return out
