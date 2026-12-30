"""Generated from Smithy shape ``com.amazonaws.xray#TraceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.trace_summary

TraceSummaryList: TypeAlias = list["capo_xray.types.trace_summary.TraceSummary"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> TraceSummaryList:
    import capo_xray.types.trace_summary

    out: TraceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.trace_summary.deserialize_json(item))
    return out
