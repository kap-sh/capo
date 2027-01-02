"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#ListVoiceConnectorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.string
    import capo_chime_sdk_voice.types.voice_connector_list


class ListVoiceConnectorsResponse(TypedDict, closed=True):
    voice_connectors: NotRequired[
        "capo_chime_sdk_voice.types.voice_connector_list.VoiceConnectorList"
    ]
    """<p>The details of the Voice Connectors.</p>"""
    next_token: NotRequired["capo_chime_sdk_voice.types.string.String"]
    """<p>The token used to return the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListVoiceConnectorsResponse:
    out: ListVoiceConnectorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("VoiceConnectors") is not None:
        import capo_chime_sdk_voice.types.voice_connector_list

        out["voice_connectors"] = (
            capo_chime_sdk_voice.types.voice_connector_list._deserialize_json(
                data["VoiceConnectors"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
