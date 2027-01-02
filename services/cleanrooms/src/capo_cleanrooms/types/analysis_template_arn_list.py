"""Generated from Smithy shape ``com.amazonaws.cleanrooms#AnalysisTemplateArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.analysis_template_arn

AnalysisTemplateArnList: TypeAlias = list[
    "capo_cleanrooms.types.analysis_template_arn.AnalysisTemplateArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalysisTemplateArnList) -> list:
    return list(value)
