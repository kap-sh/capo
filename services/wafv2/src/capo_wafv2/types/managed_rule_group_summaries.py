"""Generated from Smithy shape ``com.amazonaws.wafv2#ManagedRuleGroupSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.managed_rule_group_summary

ManagedRuleGroupSummaries: TypeAlias = list[
    "capo_wafv2.types.managed_rule_group_summary.ManagedRuleGroupSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ManagedRuleGroupSummaries:
    import capo_wafv2.types.managed_rule_group_summary

    out: ManagedRuleGroupSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wafv2.types.managed_rule_group_summary._deserialize_aws_json_1_1(item)
        )
    return out
