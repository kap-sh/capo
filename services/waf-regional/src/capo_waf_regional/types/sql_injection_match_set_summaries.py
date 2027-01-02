"""Generated from Smithy shape ``com.amazonaws.wafregional#SqlInjectionMatchSetSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.sql_injection_match_set_summary

SqlInjectionMatchSetSummaries: TypeAlias = list[
    "capo_waf_regional.types.sql_injection_match_set_summary.SqlInjectionMatchSetSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SqlInjectionMatchSetSummaries:
    import capo_waf_regional.types.sql_injection_match_set_summary

    out: SqlInjectionMatchSetSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_waf_regional.types.sql_injection_match_set_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
