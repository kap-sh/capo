"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#HttpsEndpointDefinition``."""

from typing_extensions import TypedDict


class HttpsEndpointDefinition(TypedDict, closed=True):
    base_url: "str"
    """The base URL of the service. Must use https:// and cannot include userinfo, a query, or a fragment."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: HttpsEndpointDefinition) -> dict:
    out: dict = {}
    out["baseUrl"] = value["base_url"]
    return out


def _deserialize_cbor(data: dict) -> HttpsEndpointDefinition:
    out: HttpsEndpointDefinition = {}  # type: ignore[typeddict-item]
    if data.get("baseUrl") is not None:
        out["base_url"] = data["baseUrl"]
    else:
        out["base_url"] = ""
    return out
