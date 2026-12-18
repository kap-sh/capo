"""Generated from Smithy shape ``com.amazonaws.pinpointemail#GetDedicatedIpsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.max_items
    import capo_pinpoint_email.types.next_token
    import capo_pinpoint_email.types.pool_name


class GetDedicatedIpsRequest(TypedDict, closed=True):
    pool_name: NotRequired["capo_pinpoint_email.types.pool_name.PoolName"]
    """<p>The name of the IP pool that the dedicated IP address is associated with.</p>"""
    next_token: NotRequired["capo_pinpoint_email.types.next_token.NextToken"]
    """<p>A token returned from a previous call to <code>GetDedicatedIps</code> to indicate the position of the dedicated IP pool in the list of IP pools.</p>"""
    page_size: NotRequired["capo_pinpoint_email.types.max_items.MaxItems"]
    """<p>The number of results to show in a single call to <code>GetDedicatedIpsRequest</code>. If the number of results is larger than the number you specified in this parameter, then the response includes a <code>NextToken</code> element, which you can use to obtain additional results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDedicatedIpsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetDedicatedIpsRequest:
    out: GetDedicatedIpsRequest = {}  # type: ignore[typeddict-item]
    if data.get("PoolName") is not None:
        out["pool_name"] = data["PoolName"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("PageSize") is not None:
        out["page_size"] = data["PageSize"]
    return out
