"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#AssessmentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.assessment_summary

AssessmentSummaryList: TypeAlias = list[
    "capo_marketplace_catalog.types.assessment_summary.AssessmentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssessmentSummaryList:
    import capo_marketplace_catalog.types.assessment_summary

    out: AssessmentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_catalog.types.assessment_summary._deserialize_json(item)
        )
    return out
