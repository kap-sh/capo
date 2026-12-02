"""Generated from Smithy shape ``com.amazonaws.credentialbroker#GetApiKeyResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker.types.api_key


class GetApiKeyResponse(TypedDict, closed=True):
    api_key: "capo_credentialbroker.types.api_key.ApiKey"
    """<p>The API key. Present it to the third-party API however that API expects, commonly a header or query parameter.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetApiKeyResponse) -> dict:
    out: dict = {}
    out["apiKey"] = value["api_key"]
    return out


def deserialize_json(data: dict) -> GetApiKeyResponse:
    out: GetApiKeyResponse = {}  # type: ignore[typeddict-item]
    if data.get("apiKey") is not None:
        out["api_key"] = data["apiKey"]
    else:
        out["api_key"] = ""
    return out


def redact_sensitive(value: GetApiKeyResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "api_key" in value:
        out["api_key"] = "*** Sensitive Data Redacted ***"
    return out
