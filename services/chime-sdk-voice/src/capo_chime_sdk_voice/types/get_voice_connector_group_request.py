"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#GetVoiceConnectorGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.non_empty_string


class GetVoiceConnectorGroupRequest(TypedDict, closed=True):
    voice_connector_group_id: (
        "capo_chime_sdk_voice.types.non_empty_string.NonEmptyString"
    )
    """<p>The Voice Connector group ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetVoiceConnectorGroupRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetVoiceConnectorGroupRequest:
    out: GetVoiceConnectorGroupRequest = {}  # type: ignore[typeddict-item]
    if data.get("VoiceConnectorGroupId") is not None:
        out["voice_connector_group_id"] = data["VoiceConnectorGroupId"]
    else:
        out["voice_connector_group_id"] = ""
    return out
