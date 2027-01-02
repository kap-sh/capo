"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.evaluation_summary

EvaluationSummaryList: TypeAlias = list[
    "capo_connect.types.evaluation_summary.EvaluationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EvaluationSummaryList:
    import capo_connect.types.evaluation_summary

    out: EvaluationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.evaluation_summary._deserialize_json(item))
    return out
