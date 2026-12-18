"""Generated from Smithy shape ``com.amazonaws.networkmanager#DeleteSseConnectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.boolean
    import capo_networkmanager.types.sse_connect_id


class DeleteSseConnectRequest(TypedDict, closed=True):
    sse_connect_id: "capo_networkmanager.types.sse_connect_id.SseConnectId"
    """<p>The ID of the SSE connect to delete.</p>"""
    dry_run: NotRequired["capo_networkmanager.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>AccessDeniedException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteSseConnectRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteSseConnectRequest:
    out: DeleteSseConnectRequest = {}  # type: ignore[typeddict-item]
    if data.get("SseConnectId") is not None:
        out["sse_connect_id"] = data["SseConnectId"]
    else:
        out["sse_connect_id"] = ""
    if data.get("DryRun") is not None:
        out["dry_run"] = data["DryRun"]
    return out
