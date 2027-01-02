"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#DASHFragmentSelector``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video_archived_media.types.dash_fragment_selector_type
    import capo_kinesis_video_archived_media.types.dash_timestamp_range


class DASHFragmentSelector(TypedDict, closed=True):
    fragment_selector_type: NotRequired[
        "capo_kinesis_video_archived_media.types.dash_fragment_selector_type.DASHFragmentSelectorType"
    ]
    """<p>The source of the timestamps for the requested media.</p> <p>When <code>FragmentSelectorType</code> is set to <code>PRODUCER_TIMESTAMP</code> and <a>GetDASHStreamingSessionURLInput$PlaybackMode</a> is <code>ON_DEMAND</code> or <code>LIVE_REPLAY</code>, the first fragment ingested with a producer timestamp within the specified <a>FragmentSelector$TimestampRange</a> is included in the media playlist. In addition, the fragments with producer timestamps within the <code>TimestampRange</code> ingested immediately following the first fragment (up to the <a>GetDASHStreamingSessionURLInput$MaxManifestFragmentResults</a> value) are included. </p> <p>Fragments that have duplicate producer timestamps are deduplicated. This means that if producers are producing a stream of fragments with producer timestamps that are approximately equal to the true clock time, the MPEG-DASH manifest will contain all of the fragments within the requested timestamp range. If some fragments are ingested within the same time range and very different points in time, only the oldest ingested collection of fragments are returned.</p> <p>When <code>FragmentSelectorType</code> is set to <code>PRODUCER_TIMESTAMP</code> and <a>GetDASHStreamingSessionURLInput$PlaybackMode</a> is <code>LIVE</code>, the producer timestamps are used in the MP4 fragments and for deduplication. But the most recently ingested fragments based on server timestamps are included in the MPEG-DASH manifest. This means that even if fragments ingested in the past have producer timestamps with values now, they are not included in the HLS media playlist.</p> <p>The default is <code>SERVER_TIMESTAMP</code>.</p>"""
    timestamp_range: NotRequired[
        "capo_kinesis_video_archived_media.types.dash_timestamp_range.DASHTimestampRange"
    ]
    """<p>The start and end of the timestamp range for the requested media.</p> <p>This value should not be present if <code>PlaybackType</code> is <code>LIVE</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DASHFragmentSelector) -> dict:
    out: dict = {}
    if "fragment_selector_type" in value:
        import capo_kinesis_video_archived_media.types.dash_fragment_selector_type

        out["FragmentSelectorType"] = (
            capo_kinesis_video_archived_media.types.dash_fragment_selector_type._serialize_json(
                value["fragment_selector_type"]
            )
        )
    if "timestamp_range" in value:
        import capo_kinesis_video_archived_media.types.dash_timestamp_range

        out["TimestampRange"] = (
            capo_kinesis_video_archived_media.types.dash_timestamp_range._serialize_json(
                value["timestamp_range"]
            )
        )
    return out
