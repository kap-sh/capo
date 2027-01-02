"""Generated from Smithy shape ``com.amazonaws.waf#ByteMatchSetSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf.types.byte_match_set_summary

ByteMatchSetSummaries: TypeAlias = list[
    "capo_waf.types.byte_match_set_summary.ByteMatchSetSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ByteMatchSetSummaries:
    import capo_waf.types.byte_match_set_summary

    out: ByteMatchSetSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_waf.types.byte_match_set_summary._deserialize_aws_json_1_1(item)
        )
    return out
