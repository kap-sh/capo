"""Generated from Smithy shape ``com.amazonaws.route53resolver#CreateFirewallRuleEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.create_firewall_rule_entry

CreateFirewallRuleEntries: TypeAlias = list[
    "capo_route53resolver.types.create_firewall_rule_entry.CreateFirewallRuleEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateFirewallRuleEntries) -> list:
    import capo_route53resolver.types.create_firewall_rule_entry

    out: list = []
    for item in value:
        out.append(
            capo_route53resolver.types.create_firewall_rule_entry._serialize_aws_json_1_1(
                item
            )
        )
    return out
