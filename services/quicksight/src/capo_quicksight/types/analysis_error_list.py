"""Generated from Smithy shape ``com.amazonaws.quicksight#AnalysisErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.analysis_error

AnalysisErrorList: TypeAlias = list[
    "capo_quicksight.types.analysis_error.AnalysisError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalysisErrorList:
    import capo_quicksight.types.analysis_error

    out: AnalysisErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.analysis_error._deserialize_json(item))
    return out
