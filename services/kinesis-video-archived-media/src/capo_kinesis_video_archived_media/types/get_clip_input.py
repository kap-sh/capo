"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#GetClipInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video_archived_media.types.clip_fragment_selector
    import capo_kinesis_video_archived_media.types.resource_arn
    import capo_kinesis_video_archived_media.types.stream_name


class GetClipInput(TypedDict, closed=True):
    stream_name: NotRequired[
        "capo_kinesis_video_archived_media.types.stream_name.StreamName"
    ]
    """<p>The name of the stream for which to retrieve the media clip. </p> <p>You must specify either the StreamName or the StreamARN. </p>"""
    stream_arn: NotRequired[
        "capo_kinesis_video_archived_media.types.resource_arn.ResourceARN"
    ]
    """<p>The Amazon Resource Name (ARN) of the stream for which to retrieve the media clip. </p> <p>You must specify either the StreamName or the StreamARN. </p>"""
    clip_fragment_selector: "capo_kinesis_video_archived_media.types.clip_fragment_selector.ClipFragmentSelector"
    """<p>The time range of the requested clip and the source of the timestamps.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetClipInput) -> dict:
    out: dict = {}
    if "stream_name" in value:
        out["StreamName"] = value["stream_name"]
    if "stream_arn" in value:
        out["StreamARN"] = value["stream_arn"]
    import capo_kinesis_video_archived_media.types.clip_fragment_selector

    out["ClipFragmentSelector"] = (
        capo_kinesis_video_archived_media.types.clip_fragment_selector._serialize_json(
            value["clip_fragment_selector"]
        )
    )
    return out
