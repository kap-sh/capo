"""Generated from Smithy shape ``com.amazonaws.rekognition#CelebrityRecognition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.celebrity_detail
    import capo_rekognition.types.timestamp


class CelebrityRecognition(TypedDict, closed=True):
    timestamp: "capo_rekognition.types.timestamp.Timestamp"
    """<p>The time, in milliseconds from the start of the video, that the celebrity was recognized. Note that <code>Timestamp</code> is not guaranteed to be accurate to the individual frame where the celebrity first appears.</p>"""
    celebrity: NotRequired["capo_rekognition.types.celebrity_detail.CelebrityDetail"]
    """<p>Information about a recognized celebrity.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CelebrityRecognition:
    out: CelebrityRecognition = {}  # type: ignore[typeddict-item]
    if data.get("Timestamp") is not None:
        out["timestamp"] = data["Timestamp"]
    else:
        out["timestamp"] = 0
    if data.get("Celebrity") is not None:
        import capo_rekognition.types.celebrity_detail

        out["celebrity"] = (
            capo_rekognition.types.celebrity_detail._deserialize_aws_json_1_1(
                data["Celebrity"]
            )
        )
    return out
