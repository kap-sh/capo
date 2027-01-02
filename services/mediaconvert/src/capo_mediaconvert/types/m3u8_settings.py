"""Generated from Smithy shape ``com.amazonaws.mediaconvert#M3u8Settings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer_min0_max500
    import capo_mediaconvert.types.__integer_min0_max1000
    import capo_mediaconvert.types.__integer_min0_max3600
    import capo_mediaconvert.types.__integer_min0_max65535
    import capo_mediaconvert.types.__integer_min0_max2147483647
    import capo_mediaconvert.types.__integer_min32_max8182
    import capo_mediaconvert.types.__integer_min_negative10000_max10000
    import capo_mediaconvert.types.__list_of__integer_min32_max8182
    import capo_mediaconvert.types.m3u8_audio_duration
    import capo_mediaconvert.types.m3u8_data_pts_control
    import capo_mediaconvert.types.m3u8_nielsen_id3
    import capo_mediaconvert.types.m3u8_pcr_control
    import capo_mediaconvert.types.m3u8_scte35_source
    import capo_mediaconvert.types.timed_metadata
    import capo_mediaconvert.types.ts_pts_offset


class M3u8Settings(TypedDict, closed=True):
    audio_duration: NotRequired[
        "capo_mediaconvert.types.m3u8_audio_duration.M3u8AudioDuration"
    ]
    """Specify this setting only when your output will be consumed by a downstream repackaging workflow that is sensitive to very small duration differences between video and audio. For this situation, choose Match video duration. In all other cases, keep the default value, Default codec duration. When you choose Match video duration, MediaConvert pads the output audio streams with silence or trims them to ensure that the total duration of each audio stream is at least as long as the total duration of the video stream. After padding or trimming, the audio stream duration is no more than one frame longer than the video stream. MediaConvert applies audio padding or trimming only to the end of the last segment of the output. For unsegmented outputs, MediaConvert adds padding only to the end of the file. When you keep the default value, any minor discrepancies between audio and video duration will depend on your output audio codec."""
    audio_frames_per_pes: NotRequired[
        "capo_mediaconvert.types.__integer_min0_max2147483647.__integerMin0Max2147483647"
    ]
    """The number of audio frames to insert for each PES packet."""
    audio_pids: NotRequired[
        "capo_mediaconvert.types.__list_of__integer_min32_max8182.__listOf__integerMin32Max8182"
    ]
    """Packet Identifier (PID) of the elementary audio stream(s) in the transport stream. Multiple values are accepted, and can be entered in ranges and/or by comma separation."""
    audio_pts_offset_delta: NotRequired[
        "capo_mediaconvert.types.__integer_min_negative10000_max10000.__integerMinNegative10000Max10000"
    ]
    """Manually specify the difference in PTS offset that will be applied to the audio track, in seconds or milliseconds, when you set PTS offset to Seconds or Milliseconds. Enter an integer from -10000 to 10000. Leave blank to keep the default value 0."""
    data_pts_control: NotRequired[
        "capo_mediaconvert.types.m3u8_data_pts_control.M3u8DataPtsControl"
    ]
    """If you select ALIGN_TO_VIDEO, MediaConvert writes captions and data packets with Presentation Timestamp (PTS) values greater than or equal to the first video packet PTS (MediaConvert drops captions and data packets with lesser PTS values). Keep the default value AUTO to allow all PTS values."""
    max_pcr_interval: NotRequired[
        "capo_mediaconvert.types.__integer_min0_max500.__integerMin0Max500"
    ]
    """Specify the maximum time, in milliseconds, between Program Clock References (PCRs) inserted into the transport stream."""
    nielsen_id3: NotRequired["capo_mediaconvert.types.m3u8_nielsen_id3.M3u8NielsenId3"]
    """If INSERT, Nielsen inaudible tones for media tracking will be detected in the input audio and an equivalent ID3 tag will be inserted in the output."""
    pat_interval: NotRequired[
        "capo_mediaconvert.types.__integer_min0_max1000.__integerMin0Max1000"
    ]
    """The number of milliseconds between instances of this table in the output transport stream."""
    pcr_control: NotRequired["capo_mediaconvert.types.m3u8_pcr_control.M3u8PcrControl"]
    """When set to PCR_EVERY_PES_PACKET a Program Clock Reference value is inserted for every Packetized Elementary Stream (PES) header. This parameter is effective only when the PCR PID is the same as the video or audio elementary stream."""
    pcr_pid: NotRequired[
        "capo_mediaconvert.types.__integer_min32_max8182.__integerMin32Max8182"
    ]
    """Packet Identifier (PID) of the Program Clock Reference (PCR) in the transport stream. When no value is given, the encoder will assign the same value as the Video PID."""
    pmt_interval: NotRequired[
        "capo_mediaconvert.types.__integer_min0_max1000.__integerMin0Max1000"
    ]
    """The number of milliseconds between instances of this table in the output transport stream."""
    pmt_pid: NotRequired[
        "capo_mediaconvert.types.__integer_min32_max8182.__integerMin32Max8182"
    ]
    """Packet Identifier (PID) for the Program Map Table (PMT) in the transport stream."""
    private_metadata_pid: NotRequired[
        "capo_mediaconvert.types.__integer_min32_max8182.__integerMin32Max8182"
    ]
    """Packet Identifier (PID) of the private metadata stream in the transport stream."""
    program_number: NotRequired[
        "capo_mediaconvert.types.__integer_min0_max65535.__integerMin0Max65535"
    ]
    """The value of the program number field in the Program Map Table."""
    pts_offset: NotRequired[
        "capo_mediaconvert.types.__integer_min0_max3600.__integerMin0Max3600"
    ]
    """Manually specify the initial PTS offset, in seconds, when you set PTS offset to Seconds. Enter an integer from 0 to 3600. Leave blank to keep the default value 2."""
    pts_offset_mode: NotRequired["capo_mediaconvert.types.ts_pts_offset.TsPtsOffset"]
    """Specify the initial presentation timestamp (PTS) offset for your transport stream output. To let MediaConvert automatically determine the initial PTS offset: Keep the default value, Auto. We recommend that you choose Auto for the widest player compatibility. The initial PTS will be at least two seconds and vary depending on your output's bitrate, HRD buffer size and HRD buffer initial fill percentage. To manually specify an initial PTS offset: Choose Seconds or Milliseconds. Then specify the number of seconds or milliseconds with PTS offset."""
    scte35_pid: NotRequired[
        "capo_mediaconvert.types.__integer_min32_max8182.__integerMin32Max8182"
    ]
    """Packet Identifier (PID) of the SCTE-35 stream in the transport stream."""
    scte35_source: NotRequired[
        "capo_mediaconvert.types.m3u8_scte35_source.M3u8Scte35Source"
    ]
    """For SCTE-35 markers from your input-- Choose Passthrough if you want SCTE-35 markers that appear in your input to also appear in this output. Choose None if you don't want SCTE-35 markers in this output. For SCTE-35 markers from an ESAM XML document-- Choose None if you don't want manifest conditioning. Choose Passthrough and choose Ad markers if you do want manifest conditioning. In both cases, also provide the ESAM XML as a string in the setting Signal processing notification XML. For SCTE-35 markers from your input HLS manifest-- Choose Manifest cues to pass through CUE markers in your HLS manifest as segment boundaries and SCTE-35 markers in this output at each EXT-X-CUE-OUT splice point in the input manifest."""
    timed_metadata: NotRequired["capo_mediaconvert.types.timed_metadata.TimedMetadata"]
    """Set ID3 metadata to Passthrough to include ID3 metadata in this output. This includes ID3 metadata from the following features: ID3 timestamp period, and Custom ID3 metadata inserter. To exclude this ID3 metadata in this output: set ID3 metadata to None or leave blank."""
    timed_metadata_pid: NotRequired[
        "capo_mediaconvert.types.__integer_min32_max8182.__integerMin32Max8182"
    ]
    """Packet Identifier (PID) of the ID3 metadata stream in the transport stream."""
    transport_stream_id: NotRequired[
        "capo_mediaconvert.types.__integer_min0_max65535.__integerMin0Max65535"
    ]
    """The value of the transport stream ID field in the Program Map Table."""
    video_pid: NotRequired[
        "capo_mediaconvert.types.__integer_min32_max8182.__integerMin32Max8182"
    ]
    """Packet Identifier (PID) of the elementary video stream in the transport stream."""


# --- restJson1 ser/de ---
def _serialize_json(value: M3u8Settings) -> dict:
    out: dict = {}
    if "audio_duration" in value:
        import capo_mediaconvert.types.m3u8_audio_duration

        out["audioDuration"] = (
            capo_mediaconvert.types.m3u8_audio_duration._serialize_json(
                value["audio_duration"]
            )
        )
    if "audio_frames_per_pes" in value:
        out["audioFramesPerPes"] = value["audio_frames_per_pes"]
    if "audio_pids" in value:
        import capo_mediaconvert.types.__list_of__integer_min32_max8182

        out["audioPids"] = (
            capo_mediaconvert.types.__list_of__integer_min32_max8182._serialize_json(
                value["audio_pids"]
            )
        )
    if "audio_pts_offset_delta" in value:
        out["audioPtsOffsetDelta"] = value["audio_pts_offset_delta"]
    if "data_pts_control" in value:
        import capo_mediaconvert.types.m3u8_data_pts_control

        out["dataPTSControl"] = (
            capo_mediaconvert.types.m3u8_data_pts_control._serialize_json(
                value["data_pts_control"]
            )
        )
    if "max_pcr_interval" in value:
        out["maxPcrInterval"] = value["max_pcr_interval"]
    if "nielsen_id3" in value:
        import capo_mediaconvert.types.m3u8_nielsen_id3

        out["nielsenId3"] = capo_mediaconvert.types.m3u8_nielsen_id3._serialize_json(
            value["nielsen_id3"]
        )
    if "pat_interval" in value:
        out["patInterval"] = value["pat_interval"]
    if "pcr_control" in value:
        import capo_mediaconvert.types.m3u8_pcr_control

        out["pcrControl"] = capo_mediaconvert.types.m3u8_pcr_control._serialize_json(
            value["pcr_control"]
        )
    if "pcr_pid" in value:
        out["pcrPid"] = value["pcr_pid"]
    if "pmt_interval" in value:
        out["pmtInterval"] = value["pmt_interval"]
    if "pmt_pid" in value:
        out["pmtPid"] = value["pmt_pid"]
    if "private_metadata_pid" in value:
        out["privateMetadataPid"] = value["private_metadata_pid"]
    if "program_number" in value:
        out["programNumber"] = value["program_number"]
    if "pts_offset" in value:
        out["ptsOffset"] = value["pts_offset"]
    if "pts_offset_mode" in value:
        import capo_mediaconvert.types.ts_pts_offset

        out["ptsOffsetMode"] = capo_mediaconvert.types.ts_pts_offset._serialize_json(
            value["pts_offset_mode"]
        )
    if "scte35_pid" in value:
        out["scte35Pid"] = value["scte35_pid"]
    if "scte35_source" in value:
        import capo_mediaconvert.types.m3u8_scte35_source

        out["scte35Source"] = (
            capo_mediaconvert.types.m3u8_scte35_source._serialize_json(
                value["scte35_source"]
            )
        )
    if "timed_metadata" in value:
        import capo_mediaconvert.types.timed_metadata

        out["timedMetadata"] = capo_mediaconvert.types.timed_metadata._serialize_json(
            value["timed_metadata"]
        )
    if "timed_metadata_pid" in value:
        out["timedMetadataPid"] = value["timed_metadata_pid"]
    if "transport_stream_id" in value:
        out["transportStreamId"] = value["transport_stream_id"]
    if "video_pid" in value:
        out["videoPid"] = value["video_pid"]
    return out


def _deserialize_json(data: dict) -> M3u8Settings:
    out: M3u8Settings = {}  # type: ignore[typeddict-item]
    if data.get("audioDuration") is not None:
        import capo_mediaconvert.types.m3u8_audio_duration

        out["audio_duration"] = (
            capo_mediaconvert.types.m3u8_audio_duration._deserialize_json(
                data["audioDuration"]
            )
        )
    if data.get("audioFramesPerPes") is not None:
        out["audio_frames_per_pes"] = data["audioFramesPerPes"]
    if data.get("audioPids") is not None:
        import capo_mediaconvert.types.__list_of__integer_min32_max8182

        out["audio_pids"] = (
            capo_mediaconvert.types.__list_of__integer_min32_max8182._deserialize_json(
                data["audioPids"]
            )
        )
    if data.get("audioPtsOffsetDelta") is not None:
        out["audio_pts_offset_delta"] = data["audioPtsOffsetDelta"]
    if data.get("dataPTSControl") is not None:
        import capo_mediaconvert.types.m3u8_data_pts_control

        out["data_pts_control"] = (
            capo_mediaconvert.types.m3u8_data_pts_control._deserialize_json(
                data["dataPTSControl"]
            )
        )
    if data.get("maxPcrInterval") is not None:
        out["max_pcr_interval"] = data["maxPcrInterval"]
    if data.get("nielsenId3") is not None:
        import capo_mediaconvert.types.m3u8_nielsen_id3

        out["nielsen_id3"] = capo_mediaconvert.types.m3u8_nielsen_id3._deserialize_json(
            data["nielsenId3"]
        )
    if data.get("patInterval") is not None:
        out["pat_interval"] = data["patInterval"]
    if data.get("pcrControl") is not None:
        import capo_mediaconvert.types.m3u8_pcr_control

        out["pcr_control"] = capo_mediaconvert.types.m3u8_pcr_control._deserialize_json(
            data["pcrControl"]
        )
    if data.get("pcrPid") is not None:
        out["pcr_pid"] = data["pcrPid"]
    if data.get("pmtInterval") is not None:
        out["pmt_interval"] = data["pmtInterval"]
    if data.get("pmtPid") is not None:
        out["pmt_pid"] = data["pmtPid"]
    if data.get("privateMetadataPid") is not None:
        out["private_metadata_pid"] = data["privateMetadataPid"]
    if data.get("programNumber") is not None:
        out["program_number"] = data["programNumber"]
    if data.get("ptsOffset") is not None:
        out["pts_offset"] = data["ptsOffset"]
    if data.get("ptsOffsetMode") is not None:
        import capo_mediaconvert.types.ts_pts_offset

        out["pts_offset_mode"] = (
            capo_mediaconvert.types.ts_pts_offset._deserialize_json(
                data["ptsOffsetMode"]
            )
        )
    if data.get("scte35Pid") is not None:
        out["scte35_pid"] = data["scte35Pid"]
    if data.get("scte35Source") is not None:
        import capo_mediaconvert.types.m3u8_scte35_source

        out["scte35_source"] = (
            capo_mediaconvert.types.m3u8_scte35_source._deserialize_json(
                data["scte35Source"]
            )
        )
    if data.get("timedMetadata") is not None:
        import capo_mediaconvert.types.timed_metadata

        out["timed_metadata"] = (
            capo_mediaconvert.types.timed_metadata._deserialize_json(
                data["timedMetadata"]
            )
        )
    if data.get("timedMetadataPid") is not None:
        out["timed_metadata_pid"] = data["timedMetadataPid"]
    if data.get("transportStreamId") is not None:
        out["transport_stream_id"] = data["transportStreamId"]
    if data.get("videoPid") is not None:
        out["video_pid"] = data["videoPid"]
    return out
