"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationFormSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.evaluation_form_summary

EvaluationFormSummaryList: TypeAlias = list[
    "capo_connect.types.evaluation_form_summary.EvaluationFormSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EvaluationFormSummaryList:
    import capo_connect.types.evaluation_form_summary

    out: EvaluationFormSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.evaluation_form_summary._deserialize_json(item))
    return out
