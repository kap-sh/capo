"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#ClipFragmentSelector``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video_archived_media.types.clip_fragment_selector_type
    import capo_kinesis_video_archived_media.types.clip_timestamp_range


class ClipFragmentSelector(TypedDict, closed=True):
    fragment_selector_type: "capo_kinesis_video_archived_media.types.clip_fragment_selector_type.ClipFragmentSelectorType"
    """<p>The origin of the timestamps to use (Server or Producer).</p>"""
    timestamp_range: "capo_kinesis_video_archived_media.types.clip_timestamp_range.ClipTimestampRange"
    """<p>The range of timestamps to return.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ClipFragmentSelector) -> dict:
    out: dict = {}
    import capo_kinesis_video_archived_media.types.clip_fragment_selector_type

    out["FragmentSelectorType"] = (
        capo_kinesis_video_archived_media.types.clip_fragment_selector_type._serialize_json(
            value["fragment_selector_type"]
        )
    )
    import capo_kinesis_video_archived_media.types.clip_timestamp_range

    out["TimestampRange"] = (
        capo_kinesis_video_archived_media.types.clip_timestamp_range._serialize_json(
            value["timestamp_range"]
        )
    )
    return out
