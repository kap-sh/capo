"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#ServerEndpoint``."""

from typing_extensions import NotRequired, TypedDict


class ServerEndpoint(TypedDict, closed=True):
    endpoint: NotRequired["str"]
    """<p>The network address of the endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServerEndpoint:
    out: ServerEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("Endpoint") is not None:
        out["endpoint"] = data["Endpoint"]
    return out
