"""Generated from Smithy shape ``com.amazonaws.quicksight#AnalysisSearchFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.analysis_search_filter

AnalysisSearchFilterList: TypeAlias = list[
    "capo_quicksight.types.analysis_search_filter.AnalysisSearchFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalysisSearchFilterList) -> list:
    import capo_quicksight.types.analysis_search_filter

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.analysis_search_filter._serialize_json(item))
    return out
