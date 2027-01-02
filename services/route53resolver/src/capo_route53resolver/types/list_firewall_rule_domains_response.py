"""Generated from Smithy shape ``com.amazonaws.route53resolver#ListFirewallRuleDomainsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_rule_domains
    import capo_route53resolver.types.next_token


class ListFirewallRuleDomainsResponse(TypedDict, closed=True):
    domains: NotRequired[
        "capo_route53resolver.types.firewall_rule_domains.FirewallRuleDomains"
    ]
    """<p>The domains for the rule. See <a>FirewallRuleDomain</a>.</p>"""
    next_token: NotRequired["capo_route53resolver.types.next_token.NextToken"]
    """<p>If more domains remain than were returned in this response, DNS Firewall provides a <code>NextToken</code> value that you can use in a subsequent call to get the next batch of domains.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListFirewallRuleDomainsResponse:
    out: ListFirewallRuleDomainsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Domains") is not None:
        import capo_route53resolver.types.firewall_rule_domains

        out["domains"] = (
            capo_route53resolver.types.firewall_rule_domains._deserialize_aws_json_1_1(
                data["Domains"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
