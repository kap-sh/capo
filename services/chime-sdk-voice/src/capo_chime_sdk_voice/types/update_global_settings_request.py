"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#UpdateGlobalSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.voice_connector_settings


class UpdateGlobalSettingsRequest(TypedDict, closed=True):
    voice_connector: (
        "capo_chime_sdk_voice.types.voice_connector_settings.VoiceConnectorSettings"
    )
    """<p>The Voice Connector settings.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateGlobalSettingsRequest) -> dict:
    out: dict = {}
    import capo_chime_sdk_voice.types.voice_connector_settings

    out["VoiceConnector"] = (
        capo_chime_sdk_voice.types.voice_connector_settings._serialize_json(
            value["voice_connector"]
        )
    )
    return out
