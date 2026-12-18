"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#ListProxySessionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.next_token_string
    import capo_chime_sdk_voice.types.proxy_session_status
    import capo_chime_sdk_voice.types.result_max
    import capo_chime_sdk_voice.types.voice_connector_id


class ListProxySessionsRequest(TypedDict, closed=True):
    voice_connector_id: "capo_chime_sdk_voice.types.voice_connector_id.VoiceConnectorId"
    """<p>The Voice Connector ID.</p>"""
    status: NotRequired[
        "capo_chime_sdk_voice.types.proxy_session_status.ProxySessionStatus"
    ]
    """<p>The proxy session status.</p>"""
    next_token: NotRequired[
        "capo_chime_sdk_voice.types.next_token_string.NextTokenString"
    ]
    """<p>The token used to retrieve the next page of results.</p>"""
    max_results: NotRequired["capo_chime_sdk_voice.types.result_max.ResultMax"]
    """<p>The maximum number of results to return in a single call.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListProxySessionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListProxySessionsRequest:
    out: ListProxySessionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("VoiceConnectorId") is not None:
        out["voice_connector_id"] = data["VoiceConnectorId"]
    else:
        out["voice_connector_id"] = ""
    if data.get("Status") is not None:
        import capo_chime_sdk_voice.types.proxy_session_status

        out["status"] = (
            capo_chime_sdk_voice.types.proxy_session_status.deserialize_json(
                data["Status"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    return out
