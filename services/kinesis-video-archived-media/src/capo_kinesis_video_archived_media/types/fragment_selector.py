"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#FragmentSelector``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video_archived_media.types.fragment_selector_type
    import capo_kinesis_video_archived_media.types.timestamp_range


class FragmentSelector(TypedDict, closed=True):
    fragment_selector_type: "capo_kinesis_video_archived_media.types.fragment_selector_type.FragmentSelectorType"
    """<p>The origin of the timestamps to use (Server or Producer).</p>"""
    timestamp_range: (
        "capo_kinesis_video_archived_media.types.timestamp_range.TimestampRange"
    )
    """<p>The range of timestamps to return.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FragmentSelector) -> dict:
    out: dict = {}
    import capo_kinesis_video_archived_media.types.fragment_selector_type

    out["FragmentSelectorType"] = (
        capo_kinesis_video_archived_media.types.fragment_selector_type._serialize_json(
            value["fragment_selector_type"]
        )
    )
    import capo_kinesis_video_archived_media.types.timestamp_range

    out["TimestampRange"] = (
        capo_kinesis_video_archived_media.types.timestamp_range._serialize_json(
            value["timestamp_range"]
        )
    )
    return out
