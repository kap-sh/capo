"""Generated from Smithy shape ``com.amazonaws.wafv2#LabelSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.label_summary

LabelSummaries: TypeAlias = list["capo_wafv2.types.label_summary.LabelSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LabelSummaries:
    import capo_wafv2.types.label_summary

    out: LabelSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.label_summary._deserialize_aws_json_1_1(item))
    return out
