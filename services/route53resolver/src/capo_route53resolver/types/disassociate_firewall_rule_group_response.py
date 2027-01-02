"""Generated from Smithy shape ``com.amazonaws.route53resolver#DisassociateFirewallRuleGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_rule_group_association


class DisassociateFirewallRuleGroupResponse(TypedDict, closed=True):
    firewall_rule_group_association: NotRequired[
        "capo_route53resolver.types.firewall_rule_group_association.FirewallRuleGroupAssociation"
    ]
    """<p>The firewall rule group association that you just removed. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DisassociateFirewallRuleGroupResponse:
    out: DisassociateFirewallRuleGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("FirewallRuleGroupAssociation") is not None:
        import capo_route53resolver.types.firewall_rule_group_association

        out["firewall_rule_group_association"] = (
            capo_route53resolver.types.firewall_rule_group_association._deserialize_aws_json_1_1(
                data["FirewallRuleGroupAssociation"]
            )
        )
    return out
