"""Generated from Smithy shape ``com.amazonaws.route53resolver#FirewallRuleTypeDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_rule_type_definition

FirewallRuleTypeDefinitions: TypeAlias = list[
    "capo_route53resolver.types.firewall_rule_type_definition.FirewallRuleTypeDefinition"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FirewallRuleTypeDefinitions:
    import capo_route53resolver.types.firewall_rule_type_definition

    out: FirewallRuleTypeDefinitions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53resolver.types.firewall_rule_type_definition._deserialize_aws_json_1_1(
                item
            )
        )
    return out
