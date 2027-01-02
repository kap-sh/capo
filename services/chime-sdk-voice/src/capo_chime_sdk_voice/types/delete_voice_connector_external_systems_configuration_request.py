"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#DeleteVoiceConnectorExternalSystemsConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.voice_connector_id


class DeleteVoiceConnectorExternalSystemsConfigurationRequest(TypedDict, closed=True):
    voice_connector_id: "capo_chime_sdk_voice.types.voice_connector_id.VoiceConnectorId"
    """<p>The ID of the Voice Connector for which to delete the external system configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: DeleteVoiceConnectorExternalSystemsConfigurationRequest,
) -> dict:
    out: dict = {}
    return out
