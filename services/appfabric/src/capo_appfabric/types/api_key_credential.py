"""Generated from Smithy shape ``com.amazonaws.appfabric#ApiKeyCredential``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appfabric.types.sensitive_string2048


class ApiKeyCredential(TypedDict, closed=True):
    api_key: "capo_appfabric.types.sensitive_string2048.SensitiveString2048"
    """<p>An API key for an application.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ApiKeyCredential) -> dict:
    out: dict = {}
    out["apiKey"] = value["api_key"]
    return out


def _redact_sensitive(value: ApiKeyCredential) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "api_key" in value:
        out["api_key"] = "*** Sensitive Data Redacted ***"
    return out
