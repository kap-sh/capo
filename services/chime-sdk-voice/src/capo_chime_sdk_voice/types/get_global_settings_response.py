"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#GetGlobalSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.voice_connector_settings


class GetGlobalSettingsResponse(TypedDict, closed=True):
    voice_connector: NotRequired[
        "capo_chime_sdk_voice.types.voice_connector_settings.VoiceConnectorSettings"
    ]
    """<p>The Voice Connector settings.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetGlobalSettingsResponse:
    out: GetGlobalSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("VoiceConnector") is not None:
        import capo_chime_sdk_voice.types.voice_connector_settings

        out["voice_connector"] = (
            capo_chime_sdk_voice.types.voice_connector_settings._deserialize_json(
                data["VoiceConnector"]
            )
        )
    return out
