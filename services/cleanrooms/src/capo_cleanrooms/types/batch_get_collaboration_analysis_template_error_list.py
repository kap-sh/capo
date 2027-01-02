"""Generated from Smithy shape ``com.amazonaws.cleanrooms#BatchGetCollaborationAnalysisTemplateErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.batch_get_collaboration_analysis_template_error

BatchGetCollaborationAnalysisTemplateErrorList: TypeAlias = list[
    "capo_cleanrooms.types.batch_get_collaboration_analysis_template_error.BatchGetCollaborationAnalysisTemplateError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetCollaborationAnalysisTemplateErrorList:
    import capo_cleanrooms.types.batch_get_collaboration_analysis_template_error

    out: BatchGetCollaborationAnalysisTemplateErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.batch_get_collaboration_analysis_template_error._deserialize_json(
                item
            )
        )
    return out
