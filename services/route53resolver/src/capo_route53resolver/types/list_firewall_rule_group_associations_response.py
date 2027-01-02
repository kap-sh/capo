"""Generated from Smithy shape ``com.amazonaws.route53resolver#ListFirewallRuleGroupAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_rule_group_associations
    import capo_route53resolver.types.next_token


class ListFirewallRuleGroupAssociationsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_route53resolver.types.next_token.NextToken"]
    """<p>If objects are still available for retrieval, Resolver returns this token in the response. To retrieve the next batch of objects, provide this token in your next request.</p>"""
    firewall_rule_group_associations: NotRequired[
        "capo_route53resolver.types.firewall_rule_group_associations.FirewallRuleGroupAssociations"
    ]
    """<p>A list of your firewall rule group associations.</p> <p>This might be a partial list of the associations that you have defined. For information, see <code>MaxResults</code>. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListFirewallRuleGroupAssociationsResponse:
    out: ListFirewallRuleGroupAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("FirewallRuleGroupAssociations") is not None:
        import capo_route53resolver.types.firewall_rule_group_associations

        out["firewall_rule_group_associations"] = (
            capo_route53resolver.types.firewall_rule_group_associations._deserialize_aws_json_1_1(
                data["FirewallRuleGroupAssociations"]
            )
        )
    return out
