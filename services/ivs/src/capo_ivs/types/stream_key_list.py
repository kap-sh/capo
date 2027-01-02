"""Generated from Smithy shape ``com.amazonaws.ivs#StreamKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ivs.types.stream_key_summary

StreamKeyList: TypeAlias = list["capo_ivs.types.stream_key_summary.StreamKeySummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StreamKeyList:
    import capo_ivs.types.stream_key_summary

    out: StreamKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ivs.types.stream_key_summary._deserialize_json(item))
    return out
