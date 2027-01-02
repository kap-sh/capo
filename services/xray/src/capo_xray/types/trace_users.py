"""Generated from Smithy shape ``com.amazonaws.xray#TraceUsers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.trace_user

TraceUsers: TypeAlias = list["capo_xray.types.trace_user.TraceUser"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TraceUsers:
    import capo_xray.types.trace_user

    out: TraceUsers = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.trace_user._deserialize_json(item))
    return out
