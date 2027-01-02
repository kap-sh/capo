"""Generated from Smithy shape ``com.amazonaws.rekognition#SegmentDetection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.segment_type
    import capo_rekognition.types.shot_segment
    import capo_rekognition.types.technical_cue_segment
    import capo_rekognition.types.timecode
    import capo_rekognition.types.timestamp
    import capo_rekognition.types.u_long


class SegmentDetection(TypedDict, closed=True):
    type: NotRequired["capo_rekognition.types.segment_type.SegmentType"]
    """<p>The type of the segment. Valid values are <code>TECHNICAL_CUE</code> and <code>SHOT</code>.</p>"""
    start_timestamp_millis: "capo_rekognition.types.timestamp.Timestamp"
    """<p>The start time of the detected segment in milliseconds from the start of the video. This value is rounded down. For example, if the actual timestamp is 100.6667 milliseconds, Amazon Rekognition Video returns a value of 100 millis.</p>"""
    end_timestamp_millis: "capo_rekognition.types.timestamp.Timestamp"
    """<p>The end time of the detected segment, in milliseconds, from the start of the video. This value is rounded down.</p>"""
    duration_millis: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p>The duration of the detected segment in milliseconds. </p>"""
    start_timecode_smpte: NotRequired["capo_rekognition.types.timecode.Timecode"]
    """<p>The frame-accurate SMPTE timecode, from the start of a video, for the start of a detected segment. <code>StartTimecode</code> is in <i>HH:MM:SS:fr</i> format (and <i>;fr</i> for drop frame-rates). </p>"""
    end_timecode_smpte: NotRequired["capo_rekognition.types.timecode.Timecode"]
    """<p>The frame-accurate SMPTE timecode, from the start of a video, for the end of a detected segment. <code>EndTimecode</code> is in <i>HH:MM:SS:fr</i> format (and <i>;fr</i> for drop frame-rates).</p>"""
    duration_smpte: NotRequired["capo_rekognition.types.timecode.Timecode"]
    """<p>The duration of the timecode for the detected segment in SMPTE format.</p>"""
    technical_cue_segment: NotRequired[
        "capo_rekognition.types.technical_cue_segment.TechnicalCueSegment"
    ]
    """<p>If the segment is a technical cue, contains information about the technical cue.</p>"""
    shot_segment: NotRequired["capo_rekognition.types.shot_segment.ShotSegment"]
    """<p>If the segment is a shot detection, contains information about the shot detection.</p>"""
    start_frame_number: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p> The frame number of the start of a video segment, using a frame index that starts with 0. </p>"""
    end_frame_number: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p> The frame number at the end of a video segment, using a frame index that starts with 0. </p>"""
    duration_frames: NotRequired["capo_rekognition.types.u_long.ULong"]
    """<p> The duration of a video segment, expressed in frames. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SegmentDetection:
    out: SegmentDetection = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_rekognition.types.segment_type

        out["type"] = capo_rekognition.types.segment_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("StartTimestampMillis") is not None:
        out["start_timestamp_millis"] = data["StartTimestampMillis"]
    else:
        out["start_timestamp_millis"] = 0
    if data.get("EndTimestampMillis") is not None:
        out["end_timestamp_millis"] = data["EndTimestampMillis"]
    else:
        out["end_timestamp_millis"] = 0
    if data.get("DurationMillis") is not None:
        out["duration_millis"] = data["DurationMillis"]
    if data.get("StartTimecodeSMPTE") is not None:
        out["start_timecode_smpte"] = data["StartTimecodeSMPTE"]
    if data.get("EndTimecodeSMPTE") is not None:
        out["end_timecode_smpte"] = data["EndTimecodeSMPTE"]
    if data.get("DurationSMPTE") is not None:
        out["duration_smpte"] = data["DurationSMPTE"]
    if data.get("TechnicalCueSegment") is not None:
        import capo_rekognition.types.technical_cue_segment

        out["technical_cue_segment"] = (
            capo_rekognition.types.technical_cue_segment._deserialize_aws_json_1_1(
                data["TechnicalCueSegment"]
            )
        )
    if data.get("ShotSegment") is not None:
        import capo_rekognition.types.shot_segment

        out["shot_segment"] = (
            capo_rekognition.types.shot_segment._deserialize_aws_json_1_1(
                data["ShotSegment"]
            )
        )
    if data.get("StartFrameNumber") is not None:
        out["start_frame_number"] = data["StartFrameNumber"]
    if data.get("EndFrameNumber") is not None:
        out["end_frame_number"] = data["EndFrameNumber"]
    if data.get("DurationFrames") is not None:
        out["duration_frames"] = data["DurationFrames"]
    return out
