"""Generated from Smithy shape ``com.amazonaws.networkmanager#UpdateSseConnectResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.sse_connect


class UpdateSseConnectResponse(TypedDict, closed=True):
    sse_connect: NotRequired["capo_networkmanager.types.sse_connect.SseConnect"]
    """<p>Information about the SSE connect.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateSseConnectResponse) -> dict:
    out: dict = {}
    if "sse_connect" in value:
        import capo_networkmanager.types.sse_connect

        out["SseConnect"] = capo_networkmanager.types.sse_connect.serialize_json(
            value["sse_connect"]
        )
    return out


def deserialize_json(data: dict) -> UpdateSseConnectResponse:
    out: UpdateSseConnectResponse = {}  # type: ignore[typeddict-item]
    if data.get("SseConnect") is not None:
        import capo_networkmanager.types.sse_connect

        out["sse_connect"] = capo_networkmanager.types.sse_connect.deserialize_json(
            data["SseConnect"]
        )
    return out
