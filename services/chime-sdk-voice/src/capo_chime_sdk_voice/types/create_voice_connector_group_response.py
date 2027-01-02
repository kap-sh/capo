"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#CreateVoiceConnectorGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.voice_connector_group


class CreateVoiceConnectorGroupResponse(TypedDict, closed=True):
    voice_connector_group: NotRequired[
        "capo_chime_sdk_voice.types.voice_connector_group.VoiceConnectorGroup"
    ]
    """<p>The details of the Voice Connector group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateVoiceConnectorGroupResponse:
    out: CreateVoiceConnectorGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("VoiceConnectorGroup") is not None:
        import capo_chime_sdk_voice.types.voice_connector_group

        out["voice_connector_group"] = (
            capo_chime_sdk_voice.types.voice_connector_group._deserialize_json(
                data["VoiceConnectorGroup"]
            )
        )
    return out
