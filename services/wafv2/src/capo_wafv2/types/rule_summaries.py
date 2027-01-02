"""Generated from Smithy shape ``com.amazonaws.wafv2#RuleSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.rule_summary

RuleSummaries: TypeAlias = list["capo_wafv2.types.rule_summary.RuleSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RuleSummaries:
    import capo_wafv2.types.rule_summary

    out: RuleSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.rule_summary._deserialize_aws_json_1_1(item))
    return out
