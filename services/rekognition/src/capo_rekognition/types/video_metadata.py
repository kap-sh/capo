"""Generated from Smithy shape ``com.amazonaws.rekognition#VideoMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.float
    import capo_rekognition.types.string
    import capo_rekognition.types.u_long
    import capo_rekognition.types.video_color_range


class VideoMetadata(TypedDict, closed=True):
    codec: NotRequired["capo_rekognition.types.string.String"]
    """<p>Type of compression used in the analyzed video. </p>"""
    duration_millis: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p>Length of the video in milliseconds.</p>"""
    format: NotRequired["capo_rekognition.types.string.String"]
    """<p>Format of the analyzed video. Possible values are MP4, MOV and AVI. </p>"""
    frame_rate: NotRequired["capo_rekognition.types.float.Float"]
    """<p>Number of frames per second in the video.</p>"""
    frame_height: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p>Vertical pixel dimension of the video.</p>"""
    frame_width: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p>Horizontal pixel dimension of the video.</p>"""
    color_range: NotRequired["capo_rekognition.types.video_color_range.VideoColorRange"]
    """<p> A description of the range of luminance values in a video, either LIMITED (16 to 235) or FULL (0 to 255). </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> VideoMetadata:
    out: VideoMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Codec") is not None:
        out["codec"] = data["Codec"]
    if data.get("DurationMillis") is not None:
        out["duration_millis"] = data["DurationMillis"]
    if data.get("Format") is not None:
        out["format"] = data["Format"]
    if data.get("FrameRate") is not None:
        out["frame_rate"] = float(data["FrameRate"])
    if data.get("FrameHeight") is not None:
        out["frame_height"] = data["FrameHeight"]
    if data.get("FrameWidth") is not None:
        out["frame_width"] = data["FrameWidth"]
    if data.get("ColorRange") is not None:
        import capo_rekognition.types.video_color_range

        out["color_range"] = (
            capo_rekognition.types.video_color_range._deserialize_aws_json_1_1(
                data["ColorRange"]
            )
        )
    return out
