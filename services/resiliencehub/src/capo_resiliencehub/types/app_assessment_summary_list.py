"""Generated from Smithy shape ``com.amazonaws.resiliencehub#AppAssessmentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.app_assessment_summary

AppAssessmentSummaryList: TypeAlias = list[
    "capo_resiliencehub.types.app_assessment_summary.AppAssessmentSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AppAssessmentSummaryList:
    import capo_resiliencehub.types.app_assessment_summary

    out: AppAssessmentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehub.types.app_assessment_summary._deserialize_json(item)
        )
    return out
