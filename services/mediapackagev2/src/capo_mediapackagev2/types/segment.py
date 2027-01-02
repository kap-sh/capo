"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#Segment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackagev2.types.encryption
    import capo_mediapackagev2.types.output_timestamp_mode
    import capo_mediapackagev2.types.scte
    import capo_mediapackagev2.types.ts_id3_configuration


class Segment(TypedDict, closed=True):
    segment_duration_seconds: NotRequired["int"]
    """<p>The duration (in seconds) of each segment. Enter a value equal to, or a multiple of, the input segment duration. If the value that you enter is different from the input segment duration, MediaPackage rounds segments to the nearest multiple of the input segment duration.</p>"""
    segment_name: NotRequired["str"]
    """<p>The name that describes the segment. The name is the base name of the segment used in all content manifests inside of the endpoint. You can't use spaces in the name.</p>"""
    ts_use_audio_rendition_group: NotRequired["bool"]
    """<p>When selected, MediaPackage bundles all audio tracks in a rendition group. All other tracks in the stream can be used with any audio rendition from the group.</p>"""
    include_iframe_only_streams: NotRequired["bool"]
    """<p>When selected, the stream set includes an additional I-frame only stream, along with the other tracks. If false, this extra stream is not included. MediaPackage generates an I-frame only stream from the first rendition in the manifest. The service inserts EXT-I-FRAMES-ONLY tags in the output manifest, and then generates and includes an I-frames only playlist in the stream. This playlist permits player functionality like fast forward and rewind.</p>"""
    ts_include_dvb_subtitles: NotRequired["bool"]
    """<p>By default, MediaPackage excludes all digital video broadcasting (DVB) subtitles from the output. When selected, MediaPackage passes through DVB subtitles into the output.</p>"""
    scte: NotRequired["capo_mediapackagev2.types.scte.Scte"]
    """<p>The SCTE configuration options in the segment settings.</p>"""
    encryption: NotRequired["capo_mediapackagev2.types.encryption.Encryption"]
    output_timestamp_mode: NotRequired[
        "capo_mediapackagev2.types.output_timestamp_mode.OutputTimestampMode"
    ]
    """<p>The output timestamp mode for the origin endpoint's segments. This setting is only configurable on channels with <code>OutputLockingMode</code> set to <code>NON_EPOCH_LOCKED</code>. This value is immutable after endpoint creation. If you don't specify a value, the default is <code>PASSTHROUGH</code>.</p> <p>The allowed values are:</p> <ul> <li> <p> <code>PASSTHROUGH</code> - Output PTS (Presentation Timestamp) values pass through unchanged from the input.</p> </li> <li> <p> <code>REBASED_TO_CHANNEL_START</code> - Output PTS is rebased relative to the channel start time.</p> </li> </ul>"""
    ts_id3_configuration: NotRequired[
        "capo_mediapackagev2.types.ts_id3_configuration.TsId3Configuration"
    ]
    """<p>This setting controls the ID3 header of packed-audio segments. It applies only to origin endpoints with a <code>ContainerType</code> of <code>TS</code> on channels with an <code>InputType</code> of <code>HLS</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Segment) -> dict:
    out: dict = {}
    if "segment_duration_seconds" in value:
        out["SegmentDurationSeconds"] = value["segment_duration_seconds"]
    if "segment_name" in value:
        out["SegmentName"] = value["segment_name"]
    if "ts_use_audio_rendition_group" in value:
        out["TsUseAudioRenditionGroup"] = value["ts_use_audio_rendition_group"]
    if "include_iframe_only_streams" in value:
        out["IncludeIframeOnlyStreams"] = value["include_iframe_only_streams"]
    if "ts_include_dvb_subtitles" in value:
        out["TsIncludeDvbSubtitles"] = value["ts_include_dvb_subtitles"]
    if "scte" in value:
        import capo_mediapackagev2.types.scte

        out["Scte"] = capo_mediapackagev2.types.scte._serialize_json(value["scte"])
    if "encryption" in value:
        import capo_mediapackagev2.types.encryption

        out["Encryption"] = capo_mediapackagev2.types.encryption._serialize_json(
            value["encryption"]
        )
    if "output_timestamp_mode" in value:
        import capo_mediapackagev2.types.output_timestamp_mode

        out["OutputTimestampMode"] = (
            capo_mediapackagev2.types.output_timestamp_mode._serialize_json(
                value["output_timestamp_mode"]
            )
        )
    if "ts_id3_configuration" in value:
        import capo_mediapackagev2.types.ts_id3_configuration

        out["TsId3Configuration"] = (
            capo_mediapackagev2.types.ts_id3_configuration._serialize_json(
                value["ts_id3_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> Segment:
    out: Segment = {}  # type: ignore[typeddict-item]
    if data.get("SegmentDurationSeconds") is not None:
        out["segment_duration_seconds"] = data["SegmentDurationSeconds"]
    if data.get("SegmentName") is not None:
        out["segment_name"] = data["SegmentName"]
    if data.get("TsUseAudioRenditionGroup") is not None:
        out["ts_use_audio_rendition_group"] = data["TsUseAudioRenditionGroup"]
    if data.get("IncludeIframeOnlyStreams") is not None:
        out["include_iframe_only_streams"] = data["IncludeIframeOnlyStreams"]
    if data.get("TsIncludeDvbSubtitles") is not None:
        out["ts_include_dvb_subtitles"] = data["TsIncludeDvbSubtitles"]
    if data.get("Scte") is not None:
        import capo_mediapackagev2.types.scte

        out["scte"] = capo_mediapackagev2.types.scte._deserialize_json(data["Scte"])
    if data.get("Encryption") is not None:
        import capo_mediapackagev2.types.encryption

        out["encryption"] = capo_mediapackagev2.types.encryption._deserialize_json(
            data["Encryption"]
        )
    if data.get("OutputTimestampMode") is not None:
        import capo_mediapackagev2.types.output_timestamp_mode

        out["output_timestamp_mode"] = (
            capo_mediapackagev2.types.output_timestamp_mode._deserialize_json(
                data["OutputTimestampMode"]
            )
        )
    if data.get("TsId3Configuration") is not None:
        import capo_mediapackagev2.types.ts_id3_configuration

        out["ts_id3_configuration"] = (
            capo_mediapackagev2.types.ts_id3_configuration._deserialize_json(
                data["TsId3Configuration"]
            )
        )
    return out
