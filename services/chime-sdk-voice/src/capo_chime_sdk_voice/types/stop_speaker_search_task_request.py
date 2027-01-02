"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#StopSpeakerSearchTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.non_empty_string256
    import capo_chime_sdk_voice.types.voice_connector_id


class StopSpeakerSearchTaskRequest(TypedDict, closed=True):
    voice_connector_id: "capo_chime_sdk_voice.types.voice_connector_id.VoiceConnectorId"
    """<p>The Voice Connector ID.</p>"""
    speaker_search_task_id: (
        "capo_chime_sdk_voice.types.non_empty_string256.NonEmptyString256"
    )
    """<p>The speaker search task ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StopSpeakerSearchTaskRequest) -> dict:
    out: dict = {}
    return out
