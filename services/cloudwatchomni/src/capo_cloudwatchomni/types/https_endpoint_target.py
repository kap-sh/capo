"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#HttpsEndpointTarget``."""

from typing_extensions import NotRequired, TypedDict


class HttpsEndpointTarget(TypedDict, closed=True):
    url: NotRequired["str"]
    """The URL of the service that the run tests. Userinfo and the query string are removed when it is stored."""
    version: NotRequired["str"]
    """The build or release deployed at url."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: HttpsEndpointTarget) -> dict:
    out: dict = {}
    if "url" in value:
        out["url"] = value["url"]
    if "version" in value:
        out["version"] = value["version"]
    return out


def _deserialize_cbor(data: dict) -> HttpsEndpointTarget:
    out: HttpsEndpointTarget = {}  # type: ignore[typeddict-item]
    if data.get("url") is not None:
        out["url"] = data["url"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    return out
