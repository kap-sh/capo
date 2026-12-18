"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ListUpdatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.gateway_id
    import capo_rtbfabric.types.link_id
    import capo_rtbfabric.types.rule_id
    import capo_rtbfabric.types.update_status
    import capo_rtbfabric.types.update_type


class ListUpdatesRequest(TypedDict, closed=True):
    gateway_id: "capo_rtbfabric.types.gateway_id.GatewayId"
    """<p>The unique identifier of the gateway.</p>"""
    link_id: NotRequired["capo_rtbfabric.types.link_id.LinkId"]
    """<p>The ID of a link on this gateway, to list only that link's updates. Omit both <code>linkId</code> and <code>ruleId</code> to list the gateway's own updates.</p>"""
    rule_id: NotRequired["capo_rtbfabric.types.rule_id.RuleId"]
    """<p>The ID of a routing rule, to list only that rule's updates. Requires <code>linkId</code>, because you address a rule through its link. A <code>ruleId</code> without <code>linkId</code> fails with ValidationException.</p>"""
    type: NotRequired["capo_rtbfabric.types.update_type.UpdateType"]
    """<p>Lists only updates of this type.</p>"""
    status: NotRequired["capo_rtbfabric.types.update_status.UpdateStatus"]
    """<p>Lists only updates in this status.</p>"""
    next_token: NotRequired["str"]
    """<p>If nextToken is returned, there are more results available. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return for each call.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListUpdatesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListUpdatesRequest:
    out: ListUpdatesRequest = {}  # type: ignore[typeddict-item]
    if data.get("gatewayId") is not None:
        out["gateway_id"] = data["gatewayId"]
    else:
        out["gateway_id"] = ""
    if data.get("linkId") is not None:
        out["link_id"] = data["linkId"]
    if data.get("ruleId") is not None:
        out["rule_id"] = data["ruleId"]
    if data.get("type") is not None:
        import capo_rtbfabric.types.update_type

        out["type"] = capo_rtbfabric.types.update_type.deserialize_json(data["type"])
    if data.get("status") is not None:
        import capo_rtbfabric.types.update_status

        out["status"] = capo_rtbfabric.types.update_status.deserialize_json(
            data["status"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
