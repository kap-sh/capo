"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PutVoiceConnectorOriginationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.origination
    import capo_chime_sdk_voice.types.voice_connector_id


class PutVoiceConnectorOriginationRequest(TypedDict, closed=True):
    voice_connector_id: "capo_chime_sdk_voice.types.voice_connector_id.VoiceConnectorId"
    """<p>The Voice Connector ID.</p>"""
    origination: "capo_chime_sdk_voice.types.origination.Origination"
    """<p>The origination settings being updated.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutVoiceConnectorOriginationRequest) -> dict:
    out: dict = {}
    import capo_chime_sdk_voice.types.origination

    out["Origination"] = capo_chime_sdk_voice.types.origination._serialize_json(
        value["origination"]
    )
    return out
