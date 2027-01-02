"""Generated from Smithy shape ``com.amazonaws.wafregional#SubscribedRuleGroupSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.subscribed_rule_group_summary

SubscribedRuleGroupSummaries: TypeAlias = list[
    "capo_waf_regional.types.subscribed_rule_group_summary.SubscribedRuleGroupSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SubscribedRuleGroupSummaries:
    import capo_waf_regional.types.subscribed_rule_group_summary

    out: SubscribedRuleGroupSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_waf_regional.types.subscribed_rule_group_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
