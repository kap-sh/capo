"""Generated from Smithy shape ``com.amazonaws.route53resolver#FirewallRuleGroupAssociations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_rule_group_association

FirewallRuleGroupAssociations: TypeAlias = list[
    "capo_route53resolver.types.firewall_rule_group_association.FirewallRuleGroupAssociation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FirewallRuleGroupAssociations:
    import capo_route53resolver.types.firewall_rule_group_association

    out: FirewallRuleGroupAssociations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53resolver.types.firewall_rule_group_association._deserialize_aws_json_1_1(
                item
            )
        )
    return out
