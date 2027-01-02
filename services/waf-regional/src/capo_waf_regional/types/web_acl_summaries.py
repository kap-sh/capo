"""Generated from Smithy shape ``com.amazonaws.wafregional#WebACLSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.web_acl_summary

WebACLSummaries: TypeAlias = list[
    "capo_waf_regional.types.web_acl_summary.WebACLSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> WebACLSummaries:
    import capo_waf_regional.types.web_acl_summary

    out: WebACLSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_waf_regional.types.web_acl_summary._deserialize_aws_json_1_1(item)
        )
    return out
