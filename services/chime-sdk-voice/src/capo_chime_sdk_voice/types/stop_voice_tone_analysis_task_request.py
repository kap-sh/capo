"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#StopVoiceToneAnalysisTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.non_empty_string256
    import capo_chime_sdk_voice.types.voice_connector_id


class StopVoiceToneAnalysisTaskRequest(TypedDict, closed=True):
    voice_connector_id: "capo_chime_sdk_voice.types.voice_connector_id.VoiceConnectorId"
    """<p>The Voice Connector ID.</p>"""
    voice_tone_analysis_task_id: (
        "capo_chime_sdk_voice.types.non_empty_string256.NonEmptyString256"
    )
    """<p>The ID of the voice tone analysis task.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StopVoiceToneAnalysisTaskRequest) -> dict:
    out: dict = {}
    return out
