"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#Fragment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video_archived_media.types.fragment_number_string
    import capo_kinesis_video_archived_media.types.long
    import capo_kinesis_video_archived_media.types.timestamp


class Fragment(TypedDict, closed=True):
    fragment_number: NotRequired[
        "capo_kinesis_video_archived_media.types.fragment_number_string.FragmentNumberString"
    ]
    """<p>The unique identifier of the fragment. This value monotonically increases based on the ingestion order.</p>"""
    fragment_size_in_bytes: "capo_kinesis_video_archived_media.types.long.Long"
    """<p>The total fragment size, including information about the fragment and contained media data.</p>"""
    producer_timestamp: NotRequired[
        "capo_kinesis_video_archived_media.types.timestamp.Timestamp"
    ]
    """<p>The timestamp from the producer corresponding to the fragment.</p>"""
    server_timestamp: NotRequired[
        "capo_kinesis_video_archived_media.types.timestamp.Timestamp"
    ]
    """<p>The timestamp from the Amazon Web Services server corresponding to the fragment.</p>"""
    fragment_length_in_milliseconds: "capo_kinesis_video_archived_media.types.long.Long"
    """<p>The playback duration or other time value associated with the fragment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Fragment:
    out: Fragment = {}  # type: ignore[typeddict-item]
    if data.get("FragmentNumber") is not None:
        out["fragment_number"] = data["FragmentNumber"]
    if data.get("FragmentSizeInBytes") is not None:
        out["fragment_size_in_bytes"] = data["FragmentSizeInBytes"]
    else:
        out["fragment_size_in_bytes"] = 0
    if data.get("ProducerTimestamp") is not None:
        import capo_kinesis_video_archived_media.types.timestamp

        out["producer_timestamp"] = (
            capo_kinesis_video_archived_media.types.timestamp._deserialize_json(
                data["ProducerTimestamp"]
            )
        )
    if data.get("ServerTimestamp") is not None:
        import capo_kinesis_video_archived_media.types.timestamp

        out["server_timestamp"] = (
            capo_kinesis_video_archived_media.types.timestamp._deserialize_json(
                data["ServerTimestamp"]
            )
        )
    if data.get("FragmentLengthInMilliseconds") is not None:
        out["fragment_length_in_milliseconds"] = data["FragmentLengthInMilliseconds"]
    else:
        out["fragment_length_in_milliseconds"] = 0
    return out
