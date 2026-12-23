"""Generated from Smithy shape ``com.amazonaws.route53resolver#ListFirewallRuleDomainsQueryOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_domain_name
    import capo_route53resolver.types.firewall_domain_status_filter
    import capo_route53resolver.types.firewall_rule_domain_sort_by
    import capo_route53resolver.types.firewall_rule_domain_sort_order


class ListFirewallRuleDomainsQueryOptions(TypedDict, closed=True):
    domain_status: NotRequired[
        "capo_route53resolver.types.firewall_domain_status_filter.FirewallDomainStatusFilter"
    ]
    """<p>Filters the returned domains by review status. Valid values:</p> <ul> <li> <p> <code>OBSERVED</code> - DNS Firewall saw the domain in the VPCs' DNS traffic and listed it for your review. The look-back window seeds the initial observed domains. After that, a domain becomes observed when any DNS Firewall rule blocks a query for it from a VPC that uses the rule group, including rules in other rule groups, or when you remove it from the managed domain list with <code>REMOVE</code>. An observed domain can already be on the managed domain list, for example when a rule that is evaluated before the AutoAllowlist rule blocks it. An <code>ADD</code> request fails as a whole if any of its domains is already on the list, so check the list first by calling <a>ListFirewallRuleDomains</a> with <code>FirewallDomainListId</code>. The managed domain list returns each domain name with a trailing period (for example, <code>example.com.</code>), and the observed, allowed, and denied domains are returned without one (<code>example.com</code>), so remove the trailing period before you compare them. DNS Firewall keeps up to 10,000 domains in each status for a rule. While a status is full, a newly blocked domain might not be listed. Allowing or denying observed domains makes room, and so do observed domains that stop being queried. To find blocked domains that aren't listed, check your Resolver query logs. For more information, see <a href="https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/firewall-advanced-automated-allowlists.html#firewall-advanced-automated-allowlists-considerations">Considerations for Automated Allowlists</a> in the <i>Amazon Route 53 Developer Guide</i>. To keep observing new domains, place a rule that blocks the domains you haven't approved after the AutoAllowlist rule. Domains from the look-back period that keep being queried and aren't blocked move to <code>ALLOWED</code> about a day after DNS Firewall reads them from the look-back window. Observed domains can include domains that a threat protection rule blocked, and the response doesn't say which rule blocked a domain, so review them before you allow them. Place rules that block known threats before the AutoAllowlist rule in each VPC's rule evaluation order, so that an allowed domain can't bypass them.</p> </li> <li> <p> <code>ALLOWED</code> - DNS Firewall allowed queries for the domain, whether or not the domain is in the rule's managed domain list. A domain that you approve with the <code>ADD</code> operation of <a>UpdateFirewallDomains</a> is also listed as allowed. To get the domains in the managed domain list (the allowlist that the rule enforces), call <a>ListFirewallRuleDomains</a> with <code>FirewallDomainListId</code>. Names in the managed domain list end with a trailing period, and names returned for a status don't.</p> </li> <li> <p> <code>DENIED</code> - The domain was denied with the <code>DENY</code> operation of <a>UpdateFirewallDomains</a>, which also removes it from the managed domain list if it was there. A denied domain that is still queried and not blocked can move to <code>ALLOWED</code>.</p> </li> </ul> <p>If you don't specify a value, the operation returns <code>OBSERVED</code> domains.</p>"""
    sort_by: NotRequired[
        "capo_route53resolver.types.firewall_rule_domain_sort_by.FirewallRuleDomainSortBy"
    ]
    """<p>The attribute to sort the returned domains by. Valid values:</p> <ul> <li> <p> <code>TIME_ADDED</code> - The <code>AddedTime</code> of the domain.</p> </li> <li> <p> <code>DAILY_TOTAL</code> - The <code>Last24HourRequests</code> count.</p> </li> <li> <p> <code>TOTAL_REQUESTS</code> - The <code>TotalRequests</code> count.</p> </li> </ul> <p>If you don't specify a value, the operation sorts by <code>TIME_ADDED</code>.</p>"""
    sort_order: NotRequired[
        "capo_route53resolver.types.firewall_rule_domain_sort_order.FirewallRuleDomainSortOrder"
    ]
    """<p>The sort direction: <code>ASC</code> for ascending or <code>DESC</code> for descending. If you don't specify a value, the operation sorts in descending order.</p>"""
    domain_name_filter: NotRequired[
        "capo_route53resolver.types.firewall_domain_name.FirewallDomainName"
    ]
    """<p>Returns only the domains whose name contains this substring.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListFirewallRuleDomainsQueryOptions) -> dict:
    out: dict = {}
    if "domain_status" in value:
        import capo_route53resolver.types.firewall_domain_status_filter

        out["DomainStatus"] = (
            capo_route53resolver.types.firewall_domain_status_filter.serialize_aws_json_1_1(
                value["domain_status"]
            )
        )
    if "sort_by" in value:
        import capo_route53resolver.types.firewall_rule_domain_sort_by

        out["SortBy"] = (
            capo_route53resolver.types.firewall_rule_domain_sort_by.serialize_aws_json_1_1(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_route53resolver.types.firewall_rule_domain_sort_order

        out["SortOrder"] = (
            capo_route53resolver.types.firewall_rule_domain_sort_order.serialize_aws_json_1_1(
                value["sort_order"]
            )
        )
    if "domain_name_filter" in value:
        out["DomainNameFilter"] = value["domain_name_filter"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListFirewallRuleDomainsQueryOptions:
    out: ListFirewallRuleDomainsQueryOptions = {}  # type: ignore[typeddict-item]
    if data.get("DomainStatus") is not None:
        import capo_route53resolver.types.firewall_domain_status_filter

        out["domain_status"] = (
            capo_route53resolver.types.firewall_domain_status_filter.deserialize_aws_json_1_1(
                data["DomainStatus"]
            )
        )
    if data.get("SortBy") is not None:
        import capo_route53resolver.types.firewall_rule_domain_sort_by

        out["sort_by"] = (
            capo_route53resolver.types.firewall_rule_domain_sort_by.deserialize_aws_json_1_1(
                data["SortBy"]
            )
        )
    if data.get("SortOrder") is not None:
        import capo_route53resolver.types.firewall_rule_domain_sort_order

        out["sort_order"] = (
            capo_route53resolver.types.firewall_rule_domain_sort_order.deserialize_aws_json_1_1(
                data["SortOrder"]
            )
        )
    if data.get("DomainNameFilter") is not None:
        out["domain_name_filter"] = data["DomainNameFilter"]
    return out
