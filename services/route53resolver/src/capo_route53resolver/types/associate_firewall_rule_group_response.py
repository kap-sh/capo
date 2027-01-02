"""Generated from Smithy shape ``com.amazonaws.route53resolver#AssociateFirewallRuleGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_rule_group_association


class AssociateFirewallRuleGroupResponse(TypedDict, closed=True):
    firewall_rule_group_association: NotRequired[
        "capo_route53resolver.types.firewall_rule_group_association.FirewallRuleGroupAssociation"
    ]
    """<p>The association that you just created. The association has an ID that you can use to identify it in other requests, like update and delete.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssociateFirewallRuleGroupResponse:
    out: AssociateFirewallRuleGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("FirewallRuleGroupAssociation") is not None:
        import capo_route53resolver.types.firewall_rule_group_association

        out["firewall_rule_group_association"] = (
            capo_route53resolver.types.firewall_rule_group_association._deserialize_aws_json_1_1(
                data["FirewallRuleGroupAssociation"]
            )
        )
    return out
