"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#BatchDeleteFirewallRuleInputItem``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53globalresolver.types.resource_id


class BatchDeleteFirewallRuleInputItem(TypedDict, closed=True):
    firewall_rule_id: "capo_route53globalresolver.types.resource_id.ResourceId"
    """<p>The ID of the DNS Firewall rule to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDeleteFirewallRuleInputItem) -> dict:
    out: dict = {}
    out["firewallRuleId"] = value["firewall_rule_id"]
    return out
