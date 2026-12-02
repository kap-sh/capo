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
    """<p>Filters the returned domains by review status. Valid values:</p> <ul> <li> <p> <code>OBSERVED</code> - Domains that DNS Firewall saw in the VPCs' DNS traffic and that you haven't allowed or denied. After the look-back window, a domain is observed when any DNS Firewall rule blocks a query for it from a VPC that uses the rule group, including rules in other rule groups, or when you remove it from the managed domain list. Domains from the look-back period that keep being queried and aren't blocked move to <code>ALLOWED</code> within about a day after the rule is created.</p> </li> <li> <p> <code>ALLOWED</code> - Domains that DNS Firewall allowed queries for, whether or not they're in the rule's managed domain list.</p> </li> <li> <p> <code>DENIED</code> - Domains that were denied with the <code>DENY</code> operation. A denied domain that is still queried and not blocked can move to <code>ALLOWED</code>.</p> </li> </ul> <p>If you don't specify a value, the operation returns <code>OBSERVED</code> domains.</p>"""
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
