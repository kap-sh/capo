"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#BatchDeleteFirewallRuleOutputItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53globalresolver.types.batch_delete_firewall_rule_output_item

BatchDeleteFirewallRuleOutputItems: TypeAlias = list[
    "capo_route53globalresolver.types.batch_delete_firewall_rule_output_item.BatchDeleteFirewallRuleOutputItem"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> BatchDeleteFirewallRuleOutputItems:
    import capo_route53globalresolver.types.batch_delete_firewall_rule_output_item

    out: BatchDeleteFirewallRuleOutputItems = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route53globalresolver.types.batch_delete_firewall_rule_output_item.deserialize_json(
                item
            )
        )
    return out
