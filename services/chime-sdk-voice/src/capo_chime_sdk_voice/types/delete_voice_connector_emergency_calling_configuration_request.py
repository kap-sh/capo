"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#DeleteVoiceConnectorEmergencyCallingConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.voice_connector_id


class DeleteVoiceConnectorEmergencyCallingConfigurationRequest(TypedDict, closed=True):
    voice_connector_id: "capo_chime_sdk_voice.types.voice_connector_id.VoiceConnectorId"
    """<p>The Voice Connector ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: DeleteVoiceConnectorEmergencyCallingConfigurationRequest,
) -> dict:
    out: dict = {}
    return out
