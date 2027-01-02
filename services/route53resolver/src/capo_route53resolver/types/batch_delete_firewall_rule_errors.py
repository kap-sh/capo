"""Generated from Smithy shape ``com.amazonaws.route53resolver#BatchDeleteFirewallRuleErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53resolver.types.batch_delete_firewall_rule_error

BatchDeleteFirewallRuleErrors: TypeAlias = list[
    "capo_route53resolver.types.batch_delete_firewall_rule_error.BatchDeleteFirewallRuleError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchDeleteFirewallRuleErrors:
    import capo_route53resolver.types.batch_delete_firewall_rule_error

    out: BatchDeleteFirewallRuleErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53resolver.types.batch_delete_firewall_rule_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
