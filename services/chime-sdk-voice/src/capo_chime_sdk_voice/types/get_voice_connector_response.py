"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#GetVoiceConnectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.voice_connector


class GetVoiceConnectorResponse(TypedDict, closed=True):
    voice_connector: NotRequired[
        "capo_chime_sdk_voice.types.voice_connector.VoiceConnector"
    ]
    """<p>The Voice Connector details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetVoiceConnectorResponse:
    out: GetVoiceConnectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("VoiceConnector") is not None:
        import capo_chime_sdk_voice.types.voice_connector

        out["voice_connector"] = (
            capo_chime_sdk_voice.types.voice_connector._deserialize_json(
                data["VoiceConnector"]
            )
        )
    return out
