"""Generated from Smithy shape ``com.amazonaws.route53resolver#BatchCreateFirewallRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53resolver.types.create_firewall_rule_entries


class BatchCreateFirewallRuleRequest(TypedDict, closed=True):
    create_firewall_rule_entries: "capo_route53resolver.types.create_firewall_rule_entries.CreateFirewallRuleEntries"
    """<p>The list of firewall rules to create.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchCreateFirewallRuleRequest) -> dict:
    out: dict = {}
    import capo_route53resolver.types.create_firewall_rule_entries

    out["CreateFirewallRuleEntries"] = (
        capo_route53resolver.types.create_firewall_rule_entries._serialize_aws_json_1_1(
            value["create_firewall_rule_entries"]
        )
    )
    return out
