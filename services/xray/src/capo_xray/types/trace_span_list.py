"""Generated from Smithy shape ``com.amazonaws.xray#TraceSpanList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.retrieved_trace

TraceSpanList: TypeAlias = list["capo_xray.types.retrieved_trace.RetrievedTrace"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> TraceSpanList:
    import capo_xray.types.retrieved_trace

    out: TraceSpanList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.retrieved_trace.deserialize_json(item))
    return out
