"""Generated from Smithy shape ``com.amazonaws.route53resolver#BatchUpdateFirewallRuleErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.batch_update_firewall_rule_error

BatchUpdateFirewallRuleErrors: TypeAlias = list[
    "capo_route53resolver.types.batch_update_firewall_rule_error.BatchUpdateFirewallRuleError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchUpdateFirewallRuleErrors:
    import capo_route53resolver.types.batch_update_firewall_rule_error

    out: BatchUpdateFirewallRuleErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53resolver.types.batch_update_firewall_rule_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
