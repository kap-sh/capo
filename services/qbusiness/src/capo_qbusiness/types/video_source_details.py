"""Generated from Smithy shape ``com.amazonaws.qbusiness#VideoSourceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.long
    import capo_qbusiness.types.media_id
    import capo_qbusiness.types.string
    import capo_qbusiness.types.video_extraction_type


class VideoSourceDetails(TypedDict, closed=True):
    media_id: NotRequired["capo_qbusiness.types.media_id.MediaId"]
    """<p>Unique identifier for the video media file.</p>"""
    media_mime_type: NotRequired["capo_qbusiness.types.string.String"]
    """<p>The MIME type of the video file (e.g., video/mp4, video/avi).</p>"""
    start_time_milliseconds: NotRequired["capo_qbusiness.types.long.Long"]
    """<p>The starting timestamp in milliseconds for the relevant video segment.</p>"""
    end_time_milliseconds: NotRequired["capo_qbusiness.types.long.Long"]
    """<p>The ending timestamp in milliseconds for the relevant video segment.</p>"""
    video_extraction_type: NotRequired[
        "capo_qbusiness.types.video_extraction_type.VideoExtractionType"
    ]
    """<p>The type of video extraction performed on the content.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VideoSourceDetails:
    out: VideoSourceDetails = {}  # type: ignore[typeddict-item]
    if data.get("mediaId") is not None:
        out["media_id"] = data["mediaId"]
    if data.get("mediaMimeType") is not None:
        out["media_mime_type"] = data["mediaMimeType"]
    if data.get("startTimeMilliseconds") is not None:
        out["start_time_milliseconds"] = data["startTimeMilliseconds"]
    if data.get("endTimeMilliseconds") is not None:
        out["end_time_milliseconds"] = data["endTimeMilliseconds"]
    if data.get("videoExtractionType") is not None:
        import capo_qbusiness.types.video_extraction_type

        out["video_extraction_type"] = (
            capo_qbusiness.types.video_extraction_type._deserialize_json(
                data["videoExtractionType"]
            )
        )
    return out
