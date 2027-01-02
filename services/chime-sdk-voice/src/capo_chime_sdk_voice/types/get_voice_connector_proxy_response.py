"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#GetVoiceConnectorProxyResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.proxy


class GetVoiceConnectorProxyResponse(TypedDict, closed=True):
    proxy: NotRequired["capo_chime_sdk_voice.types.proxy.Proxy"]
    """<p>The proxy configuration details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetVoiceConnectorProxyResponse:
    out: GetVoiceConnectorProxyResponse = {}  # type: ignore[typeddict-item]
    if data.get("Proxy") is not None:
        import capo_chime_sdk_voice.types.proxy

        out["proxy"] = capo_chime_sdk_voice.types.proxy._deserialize_json(data["Proxy"])
    return out


def _redact_sensitive(value: GetVoiceConnectorProxyResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "proxy" in value:
        import capo_chime_sdk_voice.types.proxy

        out["proxy"] = capo_chime_sdk_voice.types.proxy._redact_sensitive(
            value["proxy"]
        )
    return out
