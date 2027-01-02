"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#BatchCreateFirewallRuleResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53globalresolver.types.block_override_dns_query_type
    import capo_route53globalresolver.types.block_override_ttl
    import capo_route53globalresolver.types.client_token
    import capo_route53globalresolver.types.confidence_threshold
    import capo_route53globalresolver.types.cr_resource_status
    import capo_route53globalresolver.types.dns_advanced_protection
    import capo_route53globalresolver.types.dns_query_type
    import capo_route53globalresolver.types.domain
    import capo_route53globalresolver.types.firewall_block_response
    import capo_route53globalresolver.types.firewall_rule_action
    import capo_route53globalresolver.types.firewall_rule_priority
    import capo_route53globalresolver.types.iso8601_time_string
    import capo_route53globalresolver.types.resource_description
    import capo_route53globalresolver.types.resource_id
    import capo_route53globalresolver.types.resource_name


class BatchCreateFirewallRuleResult(TypedDict, closed=True):
    action: "capo_route53globalresolver.types.firewall_rule_action.FirewallRuleAction"
    """<p>The action configured for the created firewall rule.</p>"""
    block_override_dns_type: NotRequired[
        "capo_route53globalresolver.types.block_override_dns_query_type.BlockOverrideDnsQueryType"
    ]
    """<p>The DNS record type configured for the created firewall rule's custom response.</p>"""
    block_override_domain: NotRequired["capo_route53globalresolver.types.domain.Domain"]
    """<p>The custom domain name configured for the created firewall rule's BLOCK response.</p>"""
    block_override_ttl: NotRequired[
        "capo_route53globalresolver.types.block_override_ttl.BlockOverrideTtl"
    ]
    """<p>The TTL value configured for the created firewall rule's custom response.</p>"""
    block_response: NotRequired[
        "capo_route53globalresolver.types.firewall_block_response.FirewallBlockResponse"
    ]
    """<p>The type of block response configured for the created firewall rule.</p>"""
    client_token: "capo_route53globalresolver.types.client_token.ClientToken"
    """<p>The unique string that identified the request and ensured idempotency.</p>"""
    confidence_threshold: NotRequired[
        "capo_route53globalresolver.types.confidence_threshold.ConfidenceThreshold"
    ]
    """<p>The confidence threshold configured for the created firewall rule's advanced threat detection.</p>"""
    created_at: NotRequired[
        "capo_route53globalresolver.types.iso8601_time_string.ISO8601TimeString"
    ]
    """<p>The date and time when the firewall rule was created.</p>"""
    description: NotRequired[
        "capo_route53globalresolver.types.resource_description.ResourceDescription"
    ]
    """<p>The description of the created firewall rule.</p>"""
    dns_advanced_protection: NotRequired[
        "capo_route53globalresolver.types.dns_advanced_protection.DnsAdvancedProtection"
    ]
    """<p>Whether advanced DNS threat protection is enabled for the created firewall rule.</p>"""
    firewall_domain_list_id: NotRequired[
        "capo_route53globalresolver.types.resource_id.ResourceId"
    ]
    """<p>The ID of the firewall domain list associated with the created firewall rule.</p>"""
    id: NotRequired["capo_route53globalresolver.types.resource_id.ResourceId"]
    """<p>The unique identifier of the created firewall rule.</p>"""
    managed_domain_list_name: NotRequired[
        "capo_route53globalresolver.types.resource_name.ResourceName"
    ]
    """<p>The name of the managed domain list associated with the created firewall rule.</p>"""
    name: "capo_route53globalresolver.types.resource_name.ResourceName"
    """<p>The name of the created firewall rule.</p>"""
    priority: NotRequired[
        "capo_route53globalresolver.types.firewall_rule_priority.FirewallRulePriority"
    ]
    """<p>The priority of the created firewall rule.</p>"""
    dns_view_id: "capo_route53globalresolver.types.resource_id.ResourceId"
    """<p>The ID of the DNS view associated with the created firewall rule.</p>"""
    query_type: NotRequired[
        "capo_route53globalresolver.types.dns_query_type.DnsQueryType"
    ]
    """<p>The DNS query type that the created firewall rule matches.</p>"""
    status: NotRequired[
        "capo_route53globalresolver.types.cr_resource_status.CRResourceStatus"
    ]
    """<p>The current status of the created firewall rule.</p>"""
    updated_at: NotRequired[
        "capo_route53globalresolver.types.iso8601_time_string.ISO8601TimeString"
    ]
    """<p>The date and time when the firewall rule was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchCreateFirewallRuleResult:
    out: BatchCreateFirewallRuleResult = {}  # type: ignore[typeddict-item]
    if data.get("action") is not None:
        import capo_route53globalresolver.types.firewall_rule_action

        out["action"] = (
            capo_route53globalresolver.types.firewall_rule_action._deserialize_json(
                data["action"]
            )
        )
    else:
        import typing

        out["action"] = typing.cast(
            "capo_route53globalresolver.types.firewall_rule_action.FirewallRuleAction",
            "",
        )
    if data.get("blockOverrideDnsType") is not None:
        import capo_route53globalresolver.types.block_override_dns_query_type

        out["block_override_dns_type"] = (
            capo_route53globalresolver.types.block_override_dns_query_type._deserialize_json(
                data["blockOverrideDnsType"]
            )
        )
    if data.get("blockOverrideDomain") is not None:
        out["block_override_domain"] = data["blockOverrideDomain"]
    if data.get("blockOverrideTtl") is not None:
        out["block_override_ttl"] = data["blockOverrideTtl"]
    if data.get("blockResponse") is not None:
        import capo_route53globalresolver.types.firewall_block_response

        out["block_response"] = (
            capo_route53globalresolver.types.firewall_block_response._deserialize_json(
                data["blockResponse"]
            )
        )
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    else:
        out["client_token"] = ""
    if data.get("confidenceThreshold") is not None:
        import capo_route53globalresolver.types.confidence_threshold

        out["confidence_threshold"] = (
            capo_route53globalresolver.types.confidence_threshold._deserialize_json(
                data["confidenceThreshold"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_route53globalresolver.types.iso8601_time_string

        out["created_at"] = (
            capo_route53globalresolver.types.iso8601_time_string._deserialize_json(
                data["createdAt"]
            )
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("dnsAdvancedProtection") is not None:
        import capo_route53globalresolver.types.dns_advanced_protection

        out["dns_advanced_protection"] = (
            capo_route53globalresolver.types.dns_advanced_protection._deserialize_json(
                data["dnsAdvancedProtection"]
            )
        )
    if data.get("firewallDomainListId") is not None:
        out["firewall_domain_list_id"] = data["firewallDomainListId"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("managedDomainListName") is not None:
        out["managed_domain_list_name"] = data["managedDomainListName"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("priority") is not None:
        out["priority"] = data["priority"]
    if data.get("dnsViewId") is not None:
        out["dns_view_id"] = data["dnsViewId"]
    else:
        out["dns_view_id"] = ""
    if data.get("queryType") is not None:
        out["query_type"] = data["queryType"]
    if data.get("status") is not None:
        import capo_route53globalresolver.types.cr_resource_status

        out["status"] = (
            capo_route53globalresolver.types.cr_resource_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_route53globalresolver.types.iso8601_time_string

        out["updated_at"] = (
            capo_route53globalresolver.types.iso8601_time_string._deserialize_json(
                data["updatedAt"]
            )
        )
    return out
