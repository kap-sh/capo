"""Generated from Smithy shape ``com.amazonaws.cleanrooms#CollaborationAnalysisTemplateSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.collaboration_analysis_template_summary

CollaborationAnalysisTemplateSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.collaboration_analysis_template_summary.CollaborationAnalysisTemplateSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CollaborationAnalysisTemplateSummaryList:
    import capo_cleanrooms.types.collaboration_analysis_template_summary

    out: CollaborationAnalysisTemplateSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.collaboration_analysis_template_summary._deserialize_json(
                item
            )
        )
    return out
