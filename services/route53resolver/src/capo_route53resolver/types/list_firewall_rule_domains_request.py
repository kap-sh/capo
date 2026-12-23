"""Generated from Smithy shape ``com.amazonaws.route53resolver#ListFirewallRuleDomainsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.list_firewall_rule_domains_query_options
    import capo_route53resolver.types.max_results
    import capo_route53resolver.types.next_token
    import capo_route53resolver.types.resource_id


class ListFirewallRuleDomainsRequest(TypedDict, closed=True):
    firewall_rule_group_id: "capo_route53resolver.types.resource_id.ResourceId"
    """<p>The unique identifier of the firewall rule group that contains the rule.</p>"""
    firewall_threat_protection_id: NotRequired[
        "capo_route53resolver.types.resource_id.ResourceId"
    ]
    """<p>The threat protection ID that identifies an AutoAllowlist rule. Provide this to list an AutoAllowlist rule's domains. Specify either <code>FirewallThreatProtectionId</code> or <code>FirewallDomainListId</code>, but not both.</p>"""
    firewall_domain_list_id: NotRequired[
        "capo_route53resolver.types.resource_id.ResourceId"
    ]
    """<p>The ID of the AutoAllowlist rule's managed domain list. Provide this to list the domains that the rule currently allows. Only the AutoAllowlist rule's managed domain list is accepted. In this mode, each returned domain includes only <code>DomainName</code>, which ends with a trailing period (for example, <code>example.com.</code>), and you can't specify <code>QueryOptions</code>. Specify either <code>FirewallThreatProtectionId</code> or <code>FirewallDomainListId</code>, but not both.</p>"""
    query_options: NotRequired[
        "capo_route53resolver.types.list_firewall_rule_domains_query_options.ListFirewallRuleDomainsQueryOptions"
    ]
    """<p>Optional filters and sort order for the returned domains. If you don't specify this, the operation returns the <code>OBSERVED</code> domains sorted by <code>TIME_ADDED</code> in descending order. Valid only with <code>FirewallThreatProtectionId</code>. See <a>ListFirewallRuleDomainsQueryOptions</a>.</p>"""
    max_results: NotRequired["capo_route53resolver.types.max_results.MaxResults"]
    """<p>The maximum number of domains that you want to return in a single call. If more domains remain than can be returned, the response includes a <code>NextToken</code> value that you can use in a subsequent call to get the next batch. The default is 100.</p>"""
    next_token: NotRequired["capo_route53resolver.types.next_token.NextToken"]
    """<p>For the first call to this operation, omit this value. If more domains remain than can be returned in a single call, the response includes a <code>NextToken</code> value. In your next call, specify that value to get the next batch of domains.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListFirewallRuleDomainsRequest) -> dict:
    out: dict = {}
    out["FirewallRuleGroupId"] = value["firewall_rule_group_id"]
    if "firewall_threat_protection_id" in value:
        out["FirewallThreatProtectionId"] = value["firewall_threat_protection_id"]
    if "firewall_domain_list_id" in value:
        out["FirewallDomainListId"] = value["firewall_domain_list_id"]
    if "query_options" in value:
        import capo_route53resolver.types.list_firewall_rule_domains_query_options

        out["QueryOptions"] = (
            capo_route53resolver.types.list_firewall_rule_domains_query_options.serialize_aws_json_1_1(
                value["query_options"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListFirewallRuleDomainsRequest:
    out: ListFirewallRuleDomainsRequest = {}  # type: ignore[typeddict-item]
    if data.get("FirewallRuleGroupId") is not None:
        out["firewall_rule_group_id"] = data["FirewallRuleGroupId"]
    else:
        out["firewall_rule_group_id"] = ""
    if data.get("FirewallThreatProtectionId") is not None:
        out["firewall_threat_protection_id"] = data["FirewallThreatProtectionId"]
    if data.get("FirewallDomainListId") is not None:
        out["firewall_domain_list_id"] = data["FirewallDomainListId"]
    if data.get("QueryOptions") is not None:
        import capo_route53resolver.types.list_firewall_rule_domains_query_options

        out["query_options"] = (
            capo_route53resolver.types.list_firewall_rule_domains_query_options.deserialize_aws_json_1_1(
                data["QueryOptions"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
