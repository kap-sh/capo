"""Generated from Smithy shape ``com.amazonaws.cleanrooms#AnalysisTemplateValidationStatusDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.analysis_template_validation_status_detail

AnalysisTemplateValidationStatusDetailList: TypeAlias = list[
    "capo_cleanrooms.types.analysis_template_validation_status_detail.AnalysisTemplateValidationStatusDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalysisTemplateValidationStatusDetailList:
    import capo_cleanrooms.types.analysis_template_validation_status_detail

    out: AnalysisTemplateValidationStatusDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.analysis_template_validation_status_detail._deserialize_json(
                item
            )
        )
    return out
