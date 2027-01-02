"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#ResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe_streaming.types.result

ResultList: TypeAlias = list["capo_transcribe_streaming.types.result.Result"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResultList:
    import capo_transcribe_streaming.types.result

    out: ResultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transcribe_streaming.types.result._deserialize_json(item))
    return out
