"""Generated from Smithy shape ``com.amazonaws.wafv2#ManagedRuleSetSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.managed_rule_set_summary

ManagedRuleSetSummaries: TypeAlias = list[
    "capo_wafv2.types.managed_rule_set_summary.ManagedRuleSetSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ManagedRuleSetSummaries:
    import capo_wafv2.types.managed_rule_set_summary

    out: ManagedRuleSetSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wafv2.types.managed_rule_set_summary._deserialize_aws_json_1_1(item)
        )
    return out
