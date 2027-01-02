"""Generated from Smithy shape ``com.amazonaws.xray#TraceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.trace

TraceList: TypeAlias = list["capo_xray.types.trace.Trace"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TraceList:
    import capo_xray.types.trace

    out: TraceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.trace._deserialize_json(item))
    return out
