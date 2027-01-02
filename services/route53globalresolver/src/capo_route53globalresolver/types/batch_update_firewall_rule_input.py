"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#BatchUpdateFirewallRuleInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53globalresolver.types.batch_update_firewall_rule_input_items


class BatchUpdateFirewallRuleInput(TypedDict, closed=True):
    firewall_rules: "capo_route53globalresolver.types.batch_update_firewall_rule_input_items.BatchUpdateFirewallRuleInputItems"
    """<p>The DNS Firewall rule IDs to be updated.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchUpdateFirewallRuleInput) -> dict:
    out: dict = {}
    import capo_route53globalresolver.types.batch_update_firewall_rule_input_items

    out["firewallRules"] = (
        capo_route53globalresolver.types.batch_update_firewall_rule_input_items._serialize_json(
            value["firewall_rules"]
        )
    )
    return out
