"""Generated from Smithy shape ``com.amazonaws.ivs#StreamList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.stream_summary

StreamList: TypeAlias = list["capo_ivs.types.stream_summary.StreamSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StreamList:
    import capo_ivs.types.stream_summary

    out: StreamList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs.types.stream_summary._deserialize_json(item))
    return out
