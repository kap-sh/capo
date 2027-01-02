"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#ReasonSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.reason_summary

ReasonSummaryList: TypeAlias = list[
    "capo_accessanalyzer.types.reason_summary.ReasonSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReasonSummaryList:
    import capo_accessanalyzer.types.reason_summary

    out: ReasonSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_accessanalyzer.types.reason_summary._deserialize_json(item))
    return out
