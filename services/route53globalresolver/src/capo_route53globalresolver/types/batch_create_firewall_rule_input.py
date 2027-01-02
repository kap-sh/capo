"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#BatchCreateFirewallRuleInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53globalresolver.types.batch_create_firewall_rule_input_items


class BatchCreateFirewallRuleInput(TypedDict, closed=True):
    firewall_rules: "capo_route53globalresolver.types.batch_create_firewall_rule_input_items.BatchCreateFirewallRuleInputItems"
    """<p>The <code>BatchCreateFirewallRuleInputItem</code> objects contain the information for each Firewall rule.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchCreateFirewallRuleInput) -> dict:
    out: dict = {}
    import capo_route53globalresolver.types.batch_create_firewall_rule_input_items

    out["firewallRules"] = (
        capo_route53globalresolver.types.batch_create_firewall_rule_input_items._serialize_json(
            value["firewall_rules"]
        )
    )
    return out
