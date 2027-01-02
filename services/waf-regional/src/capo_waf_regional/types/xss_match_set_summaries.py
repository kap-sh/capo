"""Generated from Smithy shape ``com.amazonaws.wafregional#XssMatchSetSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.xss_match_set_summary

XssMatchSetSummaries: TypeAlias = list[
    "capo_waf_regional.types.xss_match_set_summary.XssMatchSetSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> XssMatchSetSummaries:
    import capo_waf_regional.types.xss_match_set_summary

    out: XssMatchSetSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_waf_regional.types.xss_match_set_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
