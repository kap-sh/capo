"""Generated from Smithy shape ``com.amazonaws.route53resolver#ListResolverEndpointIpAddressesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.ip_addresses_response
    import capo_route53resolver.types.max_results
    import capo_route53resolver.types.next_token


class ListResolverEndpointIpAddressesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_route53resolver.types.next_token.NextToken"]
    """<p>If the specified endpoint has more than <code>MaxResults</code> IP addresses, you can submit another <code>ListResolverEndpointIpAddresses</code> request to get the next group of IP addresses. In the next request, specify the value of <code>NextToken</code> from the previous response. </p>"""
    max_results: NotRequired["capo_route53resolver.types.max_results.MaxResults"]
    """<p>The value that you specified for <code>MaxResults</code> in the request.</p>"""
    ip_addresses: NotRequired[
        "capo_route53resolver.types.ip_addresses_response.IpAddressesResponse"
    ]
    """<p>Information about the IP addresses in your VPC that DNS queries originate from (for outbound endpoints) or that you forward DNS queries to (for inbound endpoints).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListResolverEndpointIpAddressesResponse:
    out: ListResolverEndpointIpAddressesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("IpAddresses") is not None:
        import capo_route53resolver.types.ip_addresses_response

        out["ip_addresses"] = (
            capo_route53resolver.types.ip_addresses_response._deserialize_aws_json_1_1(
                data["IpAddresses"]
            )
        )
    return out
