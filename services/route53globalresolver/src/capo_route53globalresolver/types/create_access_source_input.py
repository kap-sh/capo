"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#CreateAccessSourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53globalresolver.types.cidr
    import capo_route53globalresolver.types.client_token
    import capo_route53globalresolver.types.dns_protocol
    import capo_route53globalresolver.types.ip_address_type
    import capo_route53globalresolver.types.resource_id
    import capo_route53globalresolver.types.resource_name_short
    import capo_route53globalresolver.types.segment_name
    import capo_route53globalresolver.types.tags


class CreateAccessSourceInput(TypedDict, closed=True):
    cidr: NotRequired["capo_route53globalresolver.types.cidr.Cidr"]
    """<p>The IP address or CIDR range that is allowed to send DNS queries to the Route 53 Global Resolver.</p>"""
    client_token: NotRequired[
        "capo_route53globalresolver.types.client_token.ClientToken"
    ]
    """<p>A unique string that identifies the request and ensures idempotency.</p>"""
    ip_address_type: NotRequired[
        "capo_route53globalresolver.types.ip_address_type.IpAddressType"
    ]
    """<p>The IP address type for this access source. Valid values are IPV4, IPV6, and NONE. If you provide a CIDR range, this defaults to IPV4; otherwise it defaults to NONE.</p>"""
    name: NotRequired[
        "capo_route53globalresolver.types.resource_name_short.ResourceNameShort"
    ]
    """<p>A descriptive name for the access source.</p>"""
    core_network_endpoint_id: NotRequired[
        "capo_route53globalresolver.types.resource_id.ResourceId"
    ]
    """<p>The ID of the core network endpoint to associate with this access source.</p>"""
    segment: NotRequired["capo_route53globalresolver.types.segment_name.SegmentName"]
    """<p>The name of the segment to associate with this access source.</p>"""
    dns_view_id: "capo_route53globalresolver.types.resource_id.ResourceId"
    """<p>The ID of the DNS view to associate with this access source.</p>"""
    protocol: "capo_route53globalresolver.types.dns_protocol.DnsProtocol"
    """<p>The DNS protocol that is permitted for this access source. Valid values are Do53 (DNS over port 53), DoT (DNS over TLS), and DoH (DNS over HTTPS).</p>"""
    tags: NotRequired["capo_route53globalresolver.types.tags.Tags"]
    """<p>Tags to associate with the access source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAccessSourceInput) -> dict:
    out: dict = {}
    if "cidr" in value:
        out["cidr"] = value["cidr"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "ip_address_type" in value:
        import capo_route53globalresolver.types.ip_address_type

        out["ipAddressType"] = (
            capo_route53globalresolver.types.ip_address_type._serialize_json(
                value["ip_address_type"]
            )
        )
    if "name" in value:
        out["name"] = value["name"]
    if "core_network_endpoint_id" in value:
        out["coreNetworkEndpointId"] = value["core_network_endpoint_id"]
    if "segment" in value:
        out["segment"] = value["segment"]
    out["dnsViewId"] = value["dns_view_id"]
    import capo_route53globalresolver.types.dns_protocol

    out["protocol"] = capo_route53globalresolver.types.dns_protocol._serialize_json(
        value["protocol"]
    )
    if "tags" in value:
        import capo_route53globalresolver.types.tags

        out["tags"] = capo_route53globalresolver.types.tags._serialize_json(
            value["tags"]
        )
    return out
