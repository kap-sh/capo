"""Generated from Smithy shape ``com.amazonaws.rekognition#LabelDetection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.label
    import capo_rekognition.types.timestamp
    import capo_rekognition.types.u_long


class LabelDetection(TypedDict, closed=True):
    timestamp: "capo_rekognition.types.timestamp.Timestamp"
    """<p>Time, in milliseconds from the start of the video, that the label was detected. Note that <code>Timestamp</code> is not guaranteed to be accurate to the individual frame where the label first appears.</p>"""
    label: NotRequired["capo_rekognition.types.label.Label"]
    """<p>Details about the detected label.</p>"""
    start_timestamp_millis: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p>The time in milliseconds defining the start of the timeline segment containing a continuously detected label.</p>"""
    end_timestamp_millis: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p>The time in milliseconds defining the end of the timeline segment containing a continuously detected label.</p>"""
    duration_millis: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p>The time duration of a segment in milliseconds, I.e. time elapsed from StartTimestampMillis to EndTimestampMillis.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> LabelDetection:
    out: LabelDetection = {}  # type: ignore[typeddict-item]
    if data.get("Timestamp") is not None:
        out["timestamp"] = data["Timestamp"]
    else:
        out["timestamp"] = 0
    if data.get("Label") is not None:
        import capo_rekognition.types.label

        out["label"] = capo_rekognition.types.label._deserialize_aws_json_1_1(
            data["Label"]
        )
    if data.get("StartTimestampMillis") is not None:
        out["start_timestamp_millis"] = data["StartTimestampMillis"]
    if data.get("EndTimestampMillis") is not None:
        out["end_timestamp_millis"] = data["EndTimestampMillis"]
    if data.get("DurationMillis") is not None:
        out["duration_millis"] = data["DurationMillis"]
    return out
