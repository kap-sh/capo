"""Generated from Smithy shape ``com.amazonaws.rekognition#TextDetectionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.text_detection
    import capo_rekognition.types.timestamp


class TextDetectionResult(TypedDict, closed=True):
    timestamp: "capo_rekognition.types.timestamp.Timestamp"
    """<p>The time, in milliseconds from the start of the video, that the text was detected. Note that <code>Timestamp</code> is not guaranteed to be accurate to the individual frame where the text first appears.</p>"""
    text_detection: NotRequired["capo_rekognition.types.text_detection.TextDetection"]
    """<p>Details about text detected in a video.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TextDetectionResult:
    out: TextDetectionResult = {}  # type: ignore[typeddict-item]
    if data.get("Timestamp") is not None:
        out["timestamp"] = data["Timestamp"]
    else:
        out["timestamp"] = 0
    if data.get("TextDetection") is not None:
        import capo_rekognition.types.text_detection

        out["text_detection"] = (
            capo_rekognition.types.text_detection._deserialize_aws_json_1_1(
                data["TextDetection"]
            )
        )
    return out
