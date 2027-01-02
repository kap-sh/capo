"""Generated from Smithy shape ``com.amazonaws.wafregional#SizeConstraintSetSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.size_constraint_set_summary

SizeConstraintSetSummaries: TypeAlias = list[
    "capo_waf_regional.types.size_constraint_set_summary.SizeConstraintSetSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SizeConstraintSetSummaries:
    import capo_waf_regional.types.size_constraint_set_summary

    out: SizeConstraintSetSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_waf_regional.types.size_constraint_set_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out
