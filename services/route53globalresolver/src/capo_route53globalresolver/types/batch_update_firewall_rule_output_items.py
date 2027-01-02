"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#BatchUpdateFirewallRuleOutputItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53globalresolver.types.batch_update_firewall_rule_output_item

BatchUpdateFirewallRuleOutputItems: TypeAlias = list[
    "capo_route53globalresolver.types.batch_update_firewall_rule_output_item.BatchUpdateFirewallRuleOutputItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchUpdateFirewallRuleOutputItems:
    import capo_route53globalresolver.types.batch_update_firewall_rule_output_item

    out: BatchUpdateFirewallRuleOutputItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53globalresolver.types.batch_update_firewall_rule_output_item._deserialize_json(
                item
            )
        )
    return out
