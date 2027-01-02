"""Generated from Smithy shape ``com.amazonaws.connect#ReferenceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.reference_summary

ReferenceSummaryList: TypeAlias = list[
    "capo_connect.types.reference_summary.ReferenceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReferenceSummaryList:
    import capo_connect.types.reference_summary

    out: ReferenceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.reference_summary._deserialize_json(item))
    return out
