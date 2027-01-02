"""Generated from Smithy shape ``com.amazonaws.appsync#CreateApiKeyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.api_key


class CreateApiKeyResponse(TypedDict, closed=True):
    api_key: NotRequired["capo_appsync.types.api_key.ApiKey"]
    """<p>The API key.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateApiKeyResponse:
    out: CreateApiKeyResponse = {}  # type: ignore[typeddict-item]
    if data.get("apiKey") is not None:
        import capo_appsync.types.api_key

        out["api_key"] = capo_appsync.types.api_key._deserialize_json(data["apiKey"])
    return out
