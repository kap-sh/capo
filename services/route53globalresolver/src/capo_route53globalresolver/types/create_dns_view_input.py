"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#CreateDNSViewInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53globalresolver.types.client_token
    import capo_route53globalresolver.types.dns_sec_validation_type
    import capo_route53globalresolver.types.edns_client_subnet_type
    import capo_route53globalresolver.types.firewall_rules_fail_open_type
    import capo_route53globalresolver.types.resource_description
    import capo_route53globalresolver.types.resource_id
    import capo_route53globalresolver.types.resource_name
    import capo_route53globalresolver.types.tags


class CreateDNSViewInput(TypedDict, closed=True):
    global_resolver_id: "capo_route53globalresolver.types.resource_id.ResourceId"
    """<p>The ID of the Route 53 Global Resolver to associate with this DNS view.</p>"""
    client_token: NotRequired[
        "capo_route53globalresolver.types.client_token.ClientToken"
    ]
    """<p>A unique string that identifies the request and ensures idempotency.</p>"""
    name: "capo_route53globalresolver.types.resource_name.ResourceName"
    """<p>A descriptive name for the DNS view.</p>"""
    dnssec_validation: NotRequired[
        "capo_route53globalresolver.types.dns_sec_validation_type.DnsSecValidationType"
    ]
    """<p>Whether to enable DNSSEC validation for DNS queries in this DNS view. When enabled, the resolver verifies the authenticity and integrity of DNS responses from public name servers for DNSSEC-signed domains.</p>"""
    edns_client_subnet: NotRequired[
        "capo_route53globalresolver.types.edns_client_subnet_type.EdnsClientSubnetType"
    ]
    """<p>Whether to enable EDNS Client Subnet injection for DNS queries in this DNS view. When enabled, client subnet information is forwarded to provide more accurate geographic-based DNS responses.</p>"""
    firewall_rules_fail_open: NotRequired[
        "capo_route53globalresolver.types.firewall_rules_fail_open_type.FirewallRulesFailOpenType"
    ]
    """<p>Determines the behavior when Route 53 Global Resolver cannot apply DNS firewall rules due to service impairment. When enabled, DNS queries are allowed through; when disabled, queries are blocked.</p>"""
    description: NotRequired[
        "capo_route53globalresolver.types.resource_description.ResourceDescription"
    ]
    """<p>An optional description for the DNS view.</p>"""
    tags: NotRequired["capo_route53globalresolver.types.tags.Tags"]
    """<p>Tags to associate with the DNS view.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDNSViewInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["name"] = value["name"]
    if "dnssec_validation" in value:
        import capo_route53globalresolver.types.dns_sec_validation_type

        out["dnssecValidation"] = (
            capo_route53globalresolver.types.dns_sec_validation_type._serialize_json(
                value["dnssec_validation"]
            )
        )
    if "edns_client_subnet" in value:
        import capo_route53globalresolver.types.edns_client_subnet_type

        out["ednsClientSubnet"] = (
            capo_route53globalresolver.types.edns_client_subnet_type._serialize_json(
                value["edns_client_subnet"]
            )
        )
    if "firewall_rules_fail_open" in value:
        import capo_route53globalresolver.types.firewall_rules_fail_open_type

        out["firewallRulesFailOpen"] = (
            capo_route53globalresolver.types.firewall_rules_fail_open_type._serialize_json(
                value["firewall_rules_fail_open"]
            )
        )
    if "description" in value:
        out["description"] = value["description"]
    if "tags" in value:
        import capo_route53globalresolver.types.tags

        out["tags"] = capo_route53globalresolver.types.tags._serialize_json(
            value["tags"]
        )
    return out
