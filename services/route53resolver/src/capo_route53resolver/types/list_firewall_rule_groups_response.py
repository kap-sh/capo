"""Generated from Smithy shape ``com.amazonaws.route53resolver#ListFirewallRuleGroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_rule_group_metadata_list
    import capo_route53resolver.types.next_token


class ListFirewallRuleGroupsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_route53resolver.types.next_token.NextToken"]
    """<p>If objects are still available for retrieval, Resolver returns this token in the response. To retrieve the next batch of objects, provide this token in your next request.</p>"""
    firewall_rule_groups: NotRequired[
        "capo_route53resolver.types.firewall_rule_group_metadata_list.FirewallRuleGroupMetadataList"
    ]
    """<p>A list of your firewall rule groups.</p> <p>This might be a partial list of the rule groups that you have defined. For information, see <code>MaxResults</code>. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListFirewallRuleGroupsResponse:
    out: ListFirewallRuleGroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("FirewallRuleGroups") is not None:
        import capo_route53resolver.types.firewall_rule_group_metadata_list

        out["firewall_rule_groups"] = (
            capo_route53resolver.types.firewall_rule_group_metadata_list._deserialize_aws_json_1_1(
                data["FirewallRuleGroups"]
            )
        )
    return out
