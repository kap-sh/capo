"""Generated from Smithy shape ``com.amazonaws.networkfirewall#ListFirewallsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_firewall.types.firewall_type
    import capo_network_firewall.types.pagination_max_results
    import capo_network_firewall.types.pagination_token
    import capo_network_firewall.types.vpc_ids


class ListFirewallsRequest(TypedDict, closed=True):
    next_token: NotRequired[
        "capo_network_firewall.types.pagination_token.PaginationToken"
    ]
    """<p>When you request a list of objects with a <code>MaxResults</code> setting, if the number of objects that are still available for retrieval exceeds the maximum you requested, Network Firewall returns a <code>NextToken</code> value in the response. To retrieve the next batch of objects, use the token returned from the prior request in your next request.</p>"""
    vpc_ids: NotRequired["capo_network_firewall.types.vpc_ids.VpcIds"]
    """<p>The unique identifiers of the VPCs that you want Network Firewall to retrieve the firewalls for. Leave this blank to retrieve all firewalls that you have defined.</p>"""
    max_results: NotRequired[
        "capo_network_firewall.types.pagination_max_results.PaginationMaxResults"
    ]
    """<p>The maximum number of objects that you want Network Firewall to return for this request. If more objects are available, in the response, Network Firewall provides a <code>NextToken</code> value that you can use in a subsequent call to get the next batch of objects.</p>"""
    firewall_type: NotRequired["capo_network_firewall.types.firewall_type.FirewallType"]
    """<p>Specifies the firewall type to filter the results by. You can specify one of the following values:</p> <ul> <li> <p> <code>IGW_FIREWALL</code> - Returns only internet gateway firewalls, which Amazon Web Services Network Security Manager creates and manages for your VPCs.</p> </li> <li> <p> <code>FIREWALL</code> - Returns only standard Network Firewall firewalls.</p> </li> </ul> <p>If you don't specify a type, the default is to return firewalls of both types.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListFirewallsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "vpc_ids" in value:
        import capo_network_firewall.types.vpc_ids

        out["VpcIds"] = capo_network_firewall.types.vpc_ids.serialize_aws_json_1_0(
            value["vpc_ids"]
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "firewall_type" in value:
        import capo_network_firewall.types.firewall_type

        out["FirewallType"] = (
            capo_network_firewall.types.firewall_type.serialize_aws_json_1_0(
                value["firewall_type"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> ListFirewallsRequest:
    out: ListFirewallsRequest = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("VpcIds") is not None:
        import capo_network_firewall.types.vpc_ids

        out["vpc_ids"] = capo_network_firewall.types.vpc_ids.deserialize_aws_json_1_0(
            data["VpcIds"]
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("FirewallType") is not None:
        import capo_network_firewall.types.firewall_type

        out["firewall_type"] = (
            capo_network_firewall.types.firewall_type.deserialize_aws_json_1_0(
                data["FirewallType"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListFirewallsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "vpc_ids" in value:
        import capo_network_firewall.types.vpc_ids

        out["VpcIds"] = capo_network_firewall.types.vpc_ids.serialize_cbor(
            value["vpc_ids"]
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "firewall_type" in value:
        import capo_network_firewall.types.firewall_type

        out["FirewallType"] = capo_network_firewall.types.firewall_type.serialize_cbor(
            value["firewall_type"]
        )
    return out


def deserialize_cbor(data: dict) -> ListFirewallsRequest:
    out: ListFirewallsRequest = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("VpcIds") is not None:
        import capo_network_firewall.types.vpc_ids

        out["vpc_ids"] = capo_network_firewall.types.vpc_ids.deserialize_cbor(
            data["VpcIds"]
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("FirewallType") is not None:
        import capo_network_firewall.types.firewall_type

        out["firewall_type"] = (
            capo_network_firewall.types.firewall_type.deserialize_cbor(
                data["FirewallType"]
            )
        )
    return out
