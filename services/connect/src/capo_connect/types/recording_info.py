"""Generated from Smithy shape ``com.amazonaws.connect#RecordingInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.fragment_number
    import capo_connect.types.media_stream_type
    import capo_connect.types.participant_type
    import capo_connect.types.recording_deletion_reason
    import capo_connect.types.recording_location
    import capo_connect.types.recording_status
    import capo_connect.types.storage_type
    import capo_connect.types.timestamp
    import capo_connect.types.unprocessed_transcript_location


class RecordingInfo(TypedDict, closed=True):
    storage_type: NotRequired["capo_connect.types.storage_type.StorageType"]
    """<p>Where the recording/transcript is stored.</p>"""
    location: NotRequired["capo_connect.types.recording_location.RecordingLocation"]
    """<p>The location, in Amazon S3, for the recording/transcript.</p>"""
    media_stream_type: NotRequired[
        "capo_connect.types.media_stream_type.MediaStreamType"
    ]
    """<p>Information about the media stream used during the conversation.</p>"""
    participant_type: NotRequired["capo_connect.types.participant_type.ParticipantType"]
    """<p>Information about the conversation participant, whether they are an agent or contact. The participant types are as follows:</p> <ul> <li> <p>All</p> </li> <li> <p>Manager</p> </li> <li> <p>Agent</p> </li> <li> <p>Customer</p> </li> <li> <p>Thirdparty</p> </li> <li> <p>Supervisor</p> </li> </ul>"""
    fragment_start_number: NotRequired[
        "capo_connect.types.fragment_number.FragmentNumber"
    ]
    """<p>The number that identifies the Kinesis Video Streams fragment where the customer audio stream started.</p>"""
    fragment_stop_number: NotRequired[
        "capo_connect.types.fragment_number.FragmentNumber"
    ]
    """<p>The number that identifies the Kinesis Video Streams fragment where the customer audio stream stopped.</p>"""
    start_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>When the conversation of the last leg of the recording started in UTC time.</p>"""
    stop_timestamp: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>When the conversation of the last leg of recording stopped in UTC time.</p>"""
    status: NotRequired["capo_connect.types.recording_status.RecordingStatus"]
    """<p>The status of the recording/transcript.</p>"""
    deletion_reason: NotRequired[
        "capo_connect.types.recording_deletion_reason.RecordingDeletionReason"
    ]
    """<p>If the recording/transcript was deleted, this is the reason entered for the deletion.</p>"""
    unprocessed_transcript_location: NotRequired[
        "capo_connect.types.unprocessed_transcript_location.UnprocessedTranscriptLocation"
    ]
    """<p> The location, in Amazon S3, for the unprocessed transcript if any media processing was performed. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecordingInfo:
    out: RecordingInfo = {}  # type: ignore[typeddict-item]
    if data.get("StorageType") is not None:
        import capo_connect.types.storage_type

        out["storage_type"] = capo_connect.types.storage_type._deserialize_json(
            data["StorageType"]
        )
    if data.get("Location") is not None:
        out["location"] = data["Location"]
    if data.get("MediaStreamType") is not None:
        import capo_connect.types.media_stream_type

        out["media_stream_type"] = (
            capo_connect.types.media_stream_type._deserialize_json(
                data["MediaStreamType"]
            )
        )
    if data.get("ParticipantType") is not None:
        import capo_connect.types.participant_type

        out["participant_type"] = capo_connect.types.participant_type._deserialize_json(
            data["ParticipantType"]
        )
    if data.get("FragmentStartNumber") is not None:
        out["fragment_start_number"] = data["FragmentStartNumber"]
    if data.get("FragmentStopNumber") is not None:
        out["fragment_stop_number"] = data["FragmentStopNumber"]
    if data.get("StartTimestamp") is not None:
        import capo_connect.types.timestamp

        out["start_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["StartTimestamp"]
        )
    if data.get("StopTimestamp") is not None:
        import capo_connect.types.timestamp

        out["stop_timestamp"] = capo_connect.types.timestamp._deserialize_json(
            data["StopTimestamp"]
        )
    if data.get("Status") is not None:
        import capo_connect.types.recording_status

        out["status"] = capo_connect.types.recording_status._deserialize_json(
            data["Status"]
        )
    if data.get("DeletionReason") is not None:
        out["deletion_reason"] = data["DeletionReason"]
    if data.get("UnprocessedTranscriptLocation") is not None:
        out["unprocessed_transcript_location"] = data["UnprocessedTranscriptLocation"]
    return out
