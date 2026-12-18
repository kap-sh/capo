"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#GetVoiceConnectorExternalSystemsConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.voice_connector_id


class GetVoiceConnectorExternalSystemsConfigurationRequest(TypedDict, closed=True):
    voice_connector_id: "capo_chime_sdk_voice.types.voice_connector_id.VoiceConnectorId"
    """<p>The ID of the Voice Connector for which to return information about the external system configuration.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetVoiceConnectorExternalSystemsConfigurationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(
    data: dict,
) -> GetVoiceConnectorExternalSystemsConfigurationRequest:
    out: GetVoiceConnectorExternalSystemsConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("VoiceConnectorId") is not None:
        out["voice_connector_id"] = data["VoiceConnectorId"]
    else:
        out["voice_connector_id"] = ""
    return out
