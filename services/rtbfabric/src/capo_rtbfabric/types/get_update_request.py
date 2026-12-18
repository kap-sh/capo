"""Generated from Smithy shape ``com.amazonaws.rtbfabric#GetUpdateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.gateway_id
    import capo_rtbfabric.types.update_id


class GetUpdateRequest(TypedDict, closed=True):
    gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId"
    """<p>The unique identifier of the gateway.</p>"""
    update_id: "capo_rtbfabric.types.update_id.UpdateId"
    """<p>The unique identifier of the update.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetUpdateRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetUpdateRequest:
    out: GetUpdateRequest = {}  # type: ignore[typeddict-item]
    if data.get("gatewayId") is not None:
        out["gateway_id"] = data["gatewayId"]
    else:
        out["gateway_id"] = ""
    if data.get("updateId") is not None:
        out["update_id"] = data["updateId"]
    else:
        out["update_id"] = ""
    return out
