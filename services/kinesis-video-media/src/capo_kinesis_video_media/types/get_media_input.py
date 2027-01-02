"""Generated from Smithy shape ``com.amazonaws.kinesisvideomedia#GetMediaInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video_media.types.resource_arn
    import capo_kinesis_video_media.types.start_selector
    import capo_kinesis_video_media.types.stream_name


class GetMediaInput(TypedDict, closed=True):
    stream_name: NotRequired["capo_kinesis_video_media.types.stream_name.StreamName"]
    """<p>The Kinesis video stream name from where you want to get the media content. If you don't specify the <code>streamName</code>, you must specify the <code>streamARN</code>.</p>"""
    stream_arn: NotRequired["capo_kinesis_video_media.types.resource_arn.ResourceARN"]
    """<p>The ARN of the stream from where you want to get the media content. If you don't specify the <code>streamARN</code>, you must specify the <code>streamName</code>.</p>"""
    start_selector: "capo_kinesis_video_media.types.start_selector.StartSelector"
    """<p>Identifies the starting chunk to get from the specified stream. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetMediaInput) -> dict:
    out: dict = {}
    if "stream_name" in value:
        out["StreamName"] = value["stream_name"]
    if "stream_arn" in value:
        out["StreamARN"] = value["stream_arn"]
    import capo_kinesis_video_media.types.start_selector

    out["StartSelector"] = (
        capo_kinesis_video_media.types.start_selector._serialize_json(
            value["start_selector"]
        )
    )
    return out
