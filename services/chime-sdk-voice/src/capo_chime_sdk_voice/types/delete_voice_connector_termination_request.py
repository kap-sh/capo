"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#DeleteVoiceConnectorTerminationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.voice_connector_id


class DeleteVoiceConnectorTerminationRequest(TypedDict, closed=True):
    voice_connector_id: "capo_chime_sdk_voice.types.voice_connector_id.VoiceConnectorId"
    """<p>The Voice Connector ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteVoiceConnectorTerminationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteVoiceConnectorTerminationRequest:
    out: DeleteVoiceConnectorTerminationRequest = {}  # type: ignore[typeddict-item]
    if data.get("VoiceConnectorId") is not None:
        out["voice_connector_id"] = data["VoiceConnectorId"]
    else:
        out["voice_connector_id"] = ""
    return out
