"""Generated from Smithy shape ``com.amazonaws.rtbfabric#PutLinkFlowsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.gateway_id
    import capo_rtbfabric.types.link_id
    import capo_rtbfabric.types.link_status
    import capo_rtbfabric.types.update_id


class PutLinkFlowsResponse(TypedDict, closed=True):
    gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId"
    """<p>The unique identifier of the gateway.</p>"""
    link_id: "capo_rtbfabric.types.link_id.LinkId"
    """<p>The unique identifier of the link.</p>"""
    status: "capo_rtbfabric.types.link_status.LinkStatus"
    """<p>The link's status. A successful call returns PENDING_UPDATE, and the link serves its prior flows until the change completes.</p>"""
    update_id: "capo_rtbfabric.types.update_id.UpdateId"
    """<p>The ID of the update this call started.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutLinkFlowsResponse) -> dict:
    out: dict = {}
    out["gatewayId"] = value["gateway_id"]
    out["linkId"] = value["link_id"]
    import capo_rtbfabric.types.link_status

    out["status"] = capo_rtbfabric.types.link_status.serialize_json(value["status"])
    out["updateId"] = value["update_id"]
    return out


def deserialize_json(data: dict) -> PutLinkFlowsResponse:
    out: PutLinkFlowsResponse = {}  # type: ignore[typeddict-item]
    if data.get("gatewayId") is not None:
        out["gateway_id"] = data["gatewayId"]
    else:
        out["gateway_id"] = ""
    if data.get("linkId") is not None:
        out["link_id"] = data["linkId"]
    else:
        out["link_id"] = ""
    if data.get("status") is not None:
        import capo_rtbfabric.types.link_status

        out["status"] = capo_rtbfabric.types.link_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast("capo_rtbfabric.types.link_status.LinkStatus", "")
    if data.get("updateId") is not None:
        out["update_id"] = data["updateId"]
    else:
        out["update_id"] = ""
    return out
