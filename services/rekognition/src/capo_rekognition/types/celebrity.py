"""Generated from Smithy shape ``com.amazonaws.rekognition#Celebrity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.compared_face
    import capo_rekognition.types.known_gender
    import capo_rekognition.types.percent
    import capo_rekognition.types.rekognition_unique_id
    import capo_rekognition.types.string
    import capo_rekognition.types.urls


class Celebrity(TypedDict, closed=True):
    urls: NotRequired["capo_rekognition.types.urls.Urls"]
    """<p>An array of URLs pointing to additional information about the celebrity. If there is no additional information about the celebrity, this list is empty.</p>"""
    name: NotRequired["capo_rekognition.types.string.String"]
    """<p>The name of the celebrity.</p>"""
    id: NotRequired["capo_rekognition.types.rekognition_unique_id.RekognitionUniqueId"]
    """<p>A unique identifier for the celebrity. </p>"""
    face: NotRequired["capo_rekognition.types.compared_face.ComparedFace"]
    """<p>Provides information about the celebrity's face, such as its location on the image.</p>"""
    match_confidence: NotRequired["capo_rekognition.types.percent.Percent"]
    """<p>The confidence, in percentage, that Amazon Rekognition has that the recognized face is the celebrity.</p>"""
    known_gender: NotRequired["capo_rekognition.types.known_gender.KnownGender"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Celebrity:
    out: Celebrity = {}  # type: ignore[typeddict-item]
    if data.get("Urls") is not None:
        import capo_rekognition.types.urls

        out["urls"] = capo_rekognition.types.urls._deserialize_aws_json_1_1(
            data["Urls"]
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Face") is not None:
        import capo_rekognition.types.compared_face

        out["face"] = capo_rekognition.types.compared_face._deserialize_aws_json_1_1(
            data["Face"]
        )
    if data.get("MatchConfidence") is not None:
        out["match_confidence"] = float(data["MatchConfidence"])
    if data.get("KnownGender") is not None:
        import capo_rekognition.types.known_gender

        out["known_gender"] = (
            capo_rekognition.types.known_gender._deserialize_aws_json_1_1(
                data["KnownGender"]
            )
        )
    return out
