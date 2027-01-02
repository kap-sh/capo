"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationFormSearchSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.evaluation_form_search_summary

EvaluationFormSearchSummaryList: TypeAlias = list[
    "capo_connect.types.evaluation_form_search_summary.EvaluationFormSearchSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EvaluationFormSearchSummaryList:
    import capo_connect.types.evaluation_form_search_summary

    out: EvaluationFormSearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.evaluation_form_search_summary._deserialize_json(item)
        )
    return out
