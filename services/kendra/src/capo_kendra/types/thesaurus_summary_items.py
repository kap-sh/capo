"""Generated from Smithy shape ``com.amazonaws.kendra#ThesaurusSummaryItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.thesaurus_summary

ThesaurusSummaryItems: TypeAlias = list[
    "capo_kendra.types.thesaurus_summary.ThesaurusSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ThesaurusSummaryItems:
    import capo_kendra.types.thesaurus_summary

    out: ThesaurusSummaryItems = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.thesaurus_summary._deserialize_aws_json_1_1(item))
    return out
