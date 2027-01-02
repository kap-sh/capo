"""Generated from Smithy shape ``com.amazonaws.wafregional#RuleGroupSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.rule_group_summary

RuleGroupSummaries: TypeAlias = list[
    "capo_waf_regional.types.rule_group_summary.RuleGroupSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RuleGroupSummaries:
    import capo_waf_regional.types.rule_group_summary

    out: RuleGroupSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_waf_regional.types.rule_group_summary._deserialize_aws_json_1_1(item)
        )
    return out
