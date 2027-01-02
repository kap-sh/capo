"""Generated from Smithy shape ``com.amazonaws.rekognition#PersonMatch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.face_match_list
    import capo_rekognition.types.person_detail
    import capo_rekognition.types.timestamp


class PersonMatch(TypedDict, closed=True):
    timestamp: "capo_rekognition.types.timestamp.Timestamp"
    """<p>The time, in milliseconds from the beginning of the video, that the person was matched in the video.</p>"""
    person: NotRequired["capo_rekognition.types.person_detail.PersonDetail"]
    """<p>Information about the matched person.</p>"""
    face_matches: NotRequired["capo_rekognition.types.face_match_list.FaceMatchList"]
    """<p>Information about the faces in the input collection that match the face of a person in the video.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PersonMatch:
    out: PersonMatch = {}  # type: ignore[typeddict-item]
    if data.get("Timestamp") is not None:
        out["timestamp"] = data["Timestamp"]
    else:
        out["timestamp"] = 0
    if data.get("Person") is not None:
        import capo_rekognition.types.person_detail

        out["person"] = capo_rekognition.types.person_detail._deserialize_aws_json_1_1(
            data["Person"]
        )
    if data.get("FaceMatches") is not None:
        import capo_rekognition.types.face_match_list

        out["face_matches"] = (
            capo_rekognition.types.face_match_list._deserialize_aws_json_1_1(
                data["FaceMatches"]
            )
        )
    return out
