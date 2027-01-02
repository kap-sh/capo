"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#ListVoiceConnectorGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.string
    import capo_chime_sdk_voice.types.voice_connector_group_list


class ListVoiceConnectorGroupsResponse(TypedDict, closed=True):
    voice_connector_groups: NotRequired[
        "capo_chime_sdk_voice.types.voice_connector_group_list.VoiceConnectorGroupList"
    ]
    """<p>The details of the Voice Connector groups.</p>"""
    next_token: NotRequired["capo_chime_sdk_voice.types.string.String"]
    """<p>The token used to return the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListVoiceConnectorGroupsResponse:
    out: ListVoiceConnectorGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("VoiceConnectorGroups") is not None:
        import capo_chime_sdk_voice.types.voice_connector_group_list

        out["voice_connector_groups"] = (
            capo_chime_sdk_voice.types.voice_connector_group_list._deserialize_json(
                data["VoiceConnectorGroups"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
