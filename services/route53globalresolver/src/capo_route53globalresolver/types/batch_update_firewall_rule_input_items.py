"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#BatchUpdateFirewallRuleInputItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53globalresolver.types.batch_update_firewall_rule_input_item

BatchUpdateFirewallRuleInputItems: TypeAlias = list[
    "capo_route53globalresolver.types.batch_update_firewall_rule_input_item.BatchUpdateFirewallRuleInputItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchUpdateFirewallRuleInputItems) -> list:
    import capo_route53globalresolver.types.batch_update_firewall_rule_input_item

    out: list = []
    for item in value:
        out.append(
            capo_route53globalresolver.types.batch_update_firewall_rule_input_item._serialize_json(
                item
            )
        )
    return out
