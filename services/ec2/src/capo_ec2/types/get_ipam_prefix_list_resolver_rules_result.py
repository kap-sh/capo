"""Generated from Smithy shape ``com.amazonaws.ec2#GetIpamPrefixListResolverRulesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_prefix_list_resolver_rule_set
    import capo_ec2.types.next_token


class GetIpamPrefixListResolverRulesResult(TypedDict, closed=True):
    rules: NotRequired[
        "capo_ec2.types.ipam_prefix_list_resolver_rule_set.IpamPrefixListResolverRuleSet"
    ]
    """<p>The CIDR selection rules for the IPAM prefix list resolver.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetIpamPrefixListResolverRulesResult:
    out: GetIpamPrefixListResolverRulesResult = {}  # type: ignore[typeddict-item]
    child_rules = el.find("ruleSet")
    if child_rules is not None:
        import capo_ec2.types.ipam_prefix_list_resolver_rule_set

        out["rules"] = (
            capo_ec2.types.ipam_prefix_list_resolver_rule_set._deserialize_ec2_query(
                child_rules
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
