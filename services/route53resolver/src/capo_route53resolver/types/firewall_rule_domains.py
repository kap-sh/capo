"""Generated from Smithy shape ``com.amazonaws.route53resolver#FirewallRuleDomains``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_rule_domain

FirewallRuleDomains: TypeAlias = list[
    "capo_route53resolver.types.firewall_rule_domain.FirewallRuleDomain"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FirewallRuleDomains:
    import capo_route53resolver.types.firewall_rule_domain

    out: FirewallRuleDomains = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53resolver.types.firewall_rule_domain._deserialize_aws_json_1_1(
                item
            )
        )
    return out
