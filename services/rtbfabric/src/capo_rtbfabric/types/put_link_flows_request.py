"""Generated from Smithy shape ``com.amazonaws.rtbfabric#PutLinkFlowsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.client_token
    import capo_rtbfabric.types.flow_list
    import capo_rtbfabric.types.gateway_id
    import capo_rtbfabric.types.link_id
    import capo_rtbfabric.types.lock_token


class PutLinkFlowsRequest(TypedDict, closed=True):
    gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId"
    """<p>The unique identifier of the gateway.</p>"""
    link_id: "capo_rtbfabric.types.link_id.LinkId"
    """<p>The unique identifier of the link.</p>"""
    client_token: NotRequired["capo_rtbfabric.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry with the same token and parameters, you get the original response without an error. If you retry with the same token but different parameters, the call fails with ValidationException. If you don't provide a token, the SDK generates one, and RTB Fabric remembers it for 8 hours. A retry returns the original <code>updateId</code> before <code>lockToken</code> is checked.</p>"""
    lock_token: "capo_rtbfabric.types.lock_token.LockToken"
    """<p>The concurrency token that you read from GetLink. If the link changed since that read, by any operation, the call fails with ConflictException.</p>"""
    flows: "capo_rtbfabric.types.flow_list.FlowList"
    """<p>The link's flows, replacing the current ones. An empty list removes every flow.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutLinkFlowsRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["lockToken"] = value["lock_token"]
    import capo_rtbfabric.types.flow_list

    out["flows"] = capo_rtbfabric.types.flow_list.serialize_json(value["flows"])
    return out


def deserialize_json(data: dict) -> PutLinkFlowsRequest:
    out: PutLinkFlowsRequest = {}  # type: ignore[typeddict-item]
    if data.get("gatewayId") is not None:
        out["gateway_id"] = data["gatewayId"]
    else:
        out["gateway_id"] = ""
    if data.get("linkId") is not None:
        out["link_id"] = data["linkId"]
    else:
        out["link_id"] = ""
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("lockToken") is not None:
        out["lock_token"] = data["lockToken"]
    else:
        out["lock_token"] = ""
    if data.get("flows") is not None:
        import capo_rtbfabric.types.flow_list

        out["flows"] = capo_rtbfabric.types.flow_list.deserialize_json(data["flows"])
    else:
        out["flows"] = []
    return out
