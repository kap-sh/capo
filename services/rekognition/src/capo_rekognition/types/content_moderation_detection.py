"""Generated from Smithy shape ``com.amazonaws.rekognition#ContentModerationDetection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.content_types
    import capo_rekognition.types.moderation_label
    import capo_rekognition.types.timestamp
    import capo_rekognition.types.u_long


class ContentModerationDetection(TypedDict, closed=True):
    timestamp: "capo_rekognition.types.timestamp.Timestamp"
    """<p>Time, in milliseconds from the beginning of the video, that the content moderation label was detected. Note that <code>Timestamp</code> is not guaranteed to be accurate to the individual frame where the moderated content first appears.</p>"""
    moderation_label: NotRequired[
        "capo_rekognition.types.moderation_label.ModerationLabel"
    ]
    """<p>The content moderation label detected by in the stored video.</p>"""
    start_timestamp_millis: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p>The time in milliseconds defining the start of the timeline segment containing a continuously detected moderation label.</p>"""
    end_timestamp_millis: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p> The time in milliseconds defining the end of the timeline segment containing a continuously detected moderation label. </p>"""
    duration_millis: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p> The time duration of a segment in milliseconds, I.e. time elapsed from StartTimestampMillis to EndTimestampMillis. </p>"""
    content_types: NotRequired["capo_rekognition.types.content_types.ContentTypes"]
    """<p>A list of predicted results for the type of content an image contains. For example, the image content might be from animation, sports, or a video game.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ContentModerationDetection:
    out: ContentModerationDetection = {}  # type: ignore[typeddict-item]
    if data.get("Timestamp") is not None:
        out["timestamp"] = data["Timestamp"]
    else:
        out["timestamp"] = 0
    if data.get("ModerationLabel") is not None:
        import capo_rekognition.types.moderation_label

        out["moderation_label"] = (
            capo_rekognition.types.moderation_label._deserialize_aws_json_1_1(
                data["ModerationLabel"]
            )
        )
    if data.get("StartTimestampMillis") is not None:
        out["start_timestamp_millis"] = data["StartTimestampMillis"]
    if data.get("EndTimestampMillis") is not None:
        out["end_timestamp_millis"] = data["EndTimestampMillis"]
    if data.get("DurationMillis") is not None:
        out["duration_millis"] = data["DurationMillis"]
    if data.get("ContentTypes") is not None:
        import capo_rekognition.types.content_types

        out["content_types"] = (
            capo_rekognition.types.content_types._deserialize_aws_json_1_1(
                data["ContentTypes"]
            )
        )
    return out
