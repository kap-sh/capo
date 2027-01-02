"""Generated from Smithy shape ``com.amazonaws.networkfirewall#ListFirewallsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.firewalls
    import capo_network_firewall.types.pagination_token


class ListFirewallsResponse(TypedDict, closed=True):
    next_token: NotRequired[
        "capo_network_firewall.types.pagination_token.PaginationToken"
    ]
    """<p>When you request a list of objects with a <code>MaxResults</code> setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a <code>NextToken</code> value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request.</p>"""
    firewalls: NotRequired["capo_network_firewall.types.firewalls.Firewalls"]
    """<p>The firewall metadata objects for the VPCs that you specified. Depending on your setting for max results and the number of firewalls you have, a single call might not be the full list. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListFirewallsResponse:
    out: ListFirewallsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Firewalls") is not None:
        import capo_network_firewall.types.firewalls

        out["firewalls"] = (
            capo_network_firewall.types.firewalls._deserialize_aws_json_1_0(
                data["Firewalls"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListFirewallsResponse:
    out: ListFirewallsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Firewalls") is not None:
        import capo_network_firewall.types.firewalls

        out["firewalls"] = capo_network_firewall.types.firewalls._deserialize_cbor(
            data["Firewalls"]
        )
    return out
