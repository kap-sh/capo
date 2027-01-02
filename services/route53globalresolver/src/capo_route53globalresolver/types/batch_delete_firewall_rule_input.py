"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#BatchDeleteFirewallRuleInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53globalresolver.types.batch_delete_firewall_rule_input_items


class BatchDeleteFirewallRuleInput(TypedDict, closed=True):
    firewall_rules: "capo_route53globalresolver.types.batch_delete_firewall_rule_input_items.BatchDeleteFirewallRuleInputItems"
    """<p>An array of the DNS Firewall IDs to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDeleteFirewallRuleInput) -> dict:
    out: dict = {}
    import capo_route53globalresolver.types.batch_delete_firewall_rule_input_items

    out["firewallRules"] = (
        capo_route53globalresolver.types.batch_delete_firewall_rule_input_items._serialize_json(
            value["firewall_rules"]
        )
    )
    return out
