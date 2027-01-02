"""Generated from Smithy shape ``com.amazonaws.wafregional#RegexPatternSetSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.regex_pattern_set_summary

RegexPatternSetSummaries: TypeAlias = list[
    "capo_waf_regional.types.regex_pattern_set_summary.RegexPatternSetSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RegexPatternSetSummaries:
    import capo_waf_regional.types.regex_pattern_set_summary

    out: RegexPatternSetSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_waf_regional.types.regex_pattern_set_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
