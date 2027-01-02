"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationSearchSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.evaluation_search_summary

EvaluationSearchSummaryList: TypeAlias = list[
    "capo_connect.types.evaluation_search_summary.EvaluationSearchSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EvaluationSearchSummaryList:
    import capo_connect.types.evaluation_search_summary

    out: EvaluationSearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.evaluation_search_summary._deserialize_json(item))
    return out
