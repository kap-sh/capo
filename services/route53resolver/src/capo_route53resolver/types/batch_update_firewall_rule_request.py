"""Generated from Smithy shape ``com.amazonaws.route53resolver#BatchUpdateFirewallRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.update_firewall_rule_entries


class BatchUpdateFirewallRuleRequest(TypedDict, closed=True):
    update_firewall_rule_entries: "capo_route53resolver.types.update_firewall_rule_entries.UpdateFirewallRuleEntries"
    """<p>The list of firewall rules to update.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchUpdateFirewallRuleRequest) -> dict:
    out: dict = {}
    import capo_route53resolver.types.update_firewall_rule_entries

    out["UpdateFirewallRuleEntries"] = (
        capo_route53resolver.types.update_firewall_rule_entries._serialize_aws_json_1_1(
            value["update_firewall_rule_entries"]
        )
    )
    return out
