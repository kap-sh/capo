"""Generated from Smithy shape ``com.amazonaws.iot#StreamsSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.stream_summary

StreamsSummary: TypeAlias = list["capo_iot.types.stream_summary.StreamSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StreamsSummary:
    import capo_iot.types.stream_summary

    out: StreamsSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.stream_summary._deserialize_json(item))
    return out
