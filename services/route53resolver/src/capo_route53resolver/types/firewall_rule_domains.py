"""Generated from Smithy shape ``com.amazonaws.route53resolver#FirewallRuleDomains``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.firewall_rule_domain

FirewallRuleDomains: TypeAlias = list[
    "capo_route53resolver.types.firewall_rule_domain.FirewallRuleDomain"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: FirewallRuleDomains) -> list:
    import capo_route53resolver.types.firewall_rule_domain

    out: list = []
    for item in value:
        out.append(
            capo_route53resolver.types.firewall_rule_domain.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> FirewallRuleDomains:
    import capo_route53resolver.types.firewall_rule_domain

    out: FirewallRuleDomains = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53resolver.types.firewall_rule_domain.deserialize_aws_json_1_1(
                item
            )
        )
    return out
