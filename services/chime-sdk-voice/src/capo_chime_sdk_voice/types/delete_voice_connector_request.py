"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#DeleteVoiceConnectorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.voice_connector_id


class DeleteVoiceConnectorRequest(TypedDict, closed=True):
    voice_connector_id: "capo_chime_sdk_voice.types.voice_connector_id.VoiceConnectorId"
    """<p>The Voice Connector ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteVoiceConnectorRequest) -> dict:
    out: dict = {}
    return out
