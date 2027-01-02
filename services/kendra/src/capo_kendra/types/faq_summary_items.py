"""Generated from Smithy shape ``com.amazonaws.kendra#FaqSummaryItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.faq_summary

FaqSummaryItems: TypeAlias = list["capo_kendra.types.faq_summary.FaqSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FaqSummaryItems:
    import capo_kendra.types.faq_summary

    out: FaqSummaryItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.faq_summary._deserialize_aws_json_1_1(item))
    return out
