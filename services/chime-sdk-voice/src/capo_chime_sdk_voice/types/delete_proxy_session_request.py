"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#DeleteProxySessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.non_empty_string128
    import capo_chime_sdk_voice.types.voice_connector_id


class DeleteProxySessionRequest(TypedDict, closed=True):
    voice_connector_id: "capo_chime_sdk_voice.types.voice_connector_id.VoiceConnectorId"
    """<p>The Voice Connector ID.</p>"""
    proxy_session_id: "capo_chime_sdk_voice.types.non_empty_string128.NonEmptyString128"
    """<p>The proxy session ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteProxySessionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteProxySessionRequest:
    out: DeleteProxySessionRequest = {}  # type: ignore[typeddict-item]
    if data.get("VoiceConnectorId") is not None:
        out["voice_connector_id"] = data["VoiceConnectorId"]
    else:
        out["voice_connector_id"] = ""
    if data.get("ProxySessionId") is not None:
        out["proxy_session_id"] = data["ProxySessionId"]
    else:
        out["proxy_session_id"] = ""
    return out
