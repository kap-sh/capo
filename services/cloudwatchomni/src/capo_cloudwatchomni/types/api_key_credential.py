"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ApiKeyCredential``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.sensitive_string


class ApiKeyCredential(TypedDict, closed=True):
    api_key_value: "capo_cloudwatchomni.types.sensitive_string.SensitiveString"
    """The API key value used to authenticate with the external system."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ApiKeyCredential) -> dict:
    out: dict = {}
    out["apiKeyValue"] = value["api_key_value"]
    return out
