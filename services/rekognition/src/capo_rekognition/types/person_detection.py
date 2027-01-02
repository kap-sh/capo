"""Generated from Smithy shape ``com.amazonaws.rekognition#PersonDetection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.person_detail
    import capo_rekognition.types.timestamp


class PersonDetection(TypedDict, closed=True):
    timestamp: "capo_rekognition.types.timestamp.Timestamp"
    """<p>The time, in milliseconds from the start of the video, that the person's path was tracked. Note that <code>Timestamp</code> is not guaranteed to be accurate to the individual frame where the person's path first appears.</p>"""
    person: NotRequired["capo_rekognition.types.person_detail.PersonDetail"]
    """<p>Details about a person whose path was tracked in a video.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PersonDetection:
    out: PersonDetection = {}  # type: ignore[typeddict-item]
    if data.get("Timestamp") is not None:
        out["timestamp"] = data["Timestamp"]
    else:
        out["timestamp"] = 0
    if data.get("Person") is not None:
        import capo_rekognition.types.person_detail

        out["person"] = capo_rekognition.types.person_detail._deserialize_aws_json_1_1(
            data["Person"]
        )
    return out
