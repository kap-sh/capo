"""Generated from Smithy shape ``com.amazonaws.qconnect#ModelSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.model_summary

ModelSummaryList: TypeAlias = list["capo_qconnect.types.model_summary.ModelSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ModelSummaryList:
    import capo_qconnect.types.model_summary

    out: ModelSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.model_summary._deserialize_json(item))
    return out
