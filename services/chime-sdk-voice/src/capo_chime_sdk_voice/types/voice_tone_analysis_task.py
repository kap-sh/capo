"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#VoiceToneAnalysisTask``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.call_details
    import capo_chime_sdk_voice.types.iso8601_timestamp
    import capo_chime_sdk_voice.types.non_empty_string
    import capo_chime_sdk_voice.types.non_empty_string256
    import capo_chime_sdk_voice.types.string


class VoiceToneAnalysisTask(TypedDict, closed=True):
    voice_tone_analysis_task_id: NotRequired[
        "capo_chime_sdk_voice.types.non_empty_string256.NonEmptyString256"
    ]
    """<p>The ID of the voice tone analysis task.</p>"""
    voice_tone_analysis_task_status: NotRequired[
        "capo_chime_sdk_voice.types.non_empty_string.NonEmptyString"
    ]
    """<p>The status of a voice tone analysis task, <code>IN_QUEUE</code>, <code>IN_PROGRESS</code>, <code>PARTIAL_SUCCESS</code>, <code>SUCCEEDED</code>, <code>FAILED</code>, or <code>STOPPED</code>.</p>"""
    call_details: NotRequired["capo_chime_sdk_voice.types.call_details.CallDetails"]
    """<p>The call details of a voice tone analysis task.</p>"""
    created_timestamp: NotRequired[
        "capo_chime_sdk_voice.types.iso8601_timestamp.Iso8601Timestamp"
    ]
    """<p>The time at which a voice tone analysis task was created.</p>"""
    updated_timestamp: NotRequired[
        "capo_chime_sdk_voice.types.iso8601_timestamp.Iso8601Timestamp"
    ]
    """<p>The time at which a voice tone analysis task was updated.</p>"""
    started_timestamp: NotRequired[
        "capo_chime_sdk_voice.types.iso8601_timestamp.Iso8601Timestamp"
    ]
    """<p>The time at which a voice tone analysis task started.</p>"""
    status_message: NotRequired["capo_chime_sdk_voice.types.string.String"]
    """<p>The status of a voice tone analysis task.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VoiceToneAnalysisTask:
    out: VoiceToneAnalysisTask = {}  # type: ignore[typeddict-item]
    if data.get("VoiceToneAnalysisTaskId") is not None:
        out["voice_tone_analysis_task_id"] = data["VoiceToneAnalysisTaskId"]
    if data.get("VoiceToneAnalysisTaskStatus") is not None:
        out["voice_tone_analysis_task_status"] = data["VoiceToneAnalysisTaskStatus"]
    if data.get("CallDetails") is not None:
        import capo_chime_sdk_voice.types.call_details

        out["call_details"] = capo_chime_sdk_voice.types.call_details._deserialize_json(
            data["CallDetails"]
        )
    if data.get("CreatedTimestamp") is not None:
        import capo_chime_sdk_voice.types.iso8601_timestamp

        out["created_timestamp"] = (
            capo_chime_sdk_voice.types.iso8601_timestamp._deserialize_json(
                data["CreatedTimestamp"]
            )
        )
    if data.get("UpdatedTimestamp") is not None:
        import capo_chime_sdk_voice.types.iso8601_timestamp

        out["updated_timestamp"] = (
            capo_chime_sdk_voice.types.iso8601_timestamp._deserialize_json(
                data["UpdatedTimestamp"]
            )
        )
    if data.get("StartedTimestamp") is not None:
        import capo_chime_sdk_voice.types.iso8601_timestamp

        out["started_timestamp"] = (
            capo_chime_sdk_voice.types.iso8601_timestamp._deserialize_json(
                data["StartedTimestamp"]
            )
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    return out
