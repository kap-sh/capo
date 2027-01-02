"""Generated from Smithy shape ``com.amazonaws.wafv2#FirewallManagerRuleGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.firewall_manager_rule_group

FirewallManagerRuleGroups: TypeAlias = list[
    "capo_wafv2.types.firewall_manager_rule_group.FirewallManagerRuleGroup"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FirewallManagerRuleGroups:
    import capo_wafv2.types.firewall_manager_rule_group

    out: FirewallManagerRuleGroups = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wafv2.types.firewall_manager_rule_group._deserialize_aws_json_1_1(item)
        )
    return out
