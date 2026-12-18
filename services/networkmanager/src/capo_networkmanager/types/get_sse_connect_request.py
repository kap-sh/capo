"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetSseConnectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.sse_connect_id


class GetSseConnectRequest(TypedDict, closed=True):
    sse_connect_id: "capo_networkmanager.types.sse_connect_id.SseConnectId"
    """<p>The ID of the SSE connect.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSseConnectRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetSseConnectRequest:
    out: GetSseConnectRequest = {}  # type: ignore[typeddict-item]
    if data.get("SseConnectId") is not None:
        out["sse_connect_id"] = data["SseConnectId"]
    else:
        out["sse_connect_id"] = ""
    return out
