"""Generated from Smithy shape ``com.amazonaws.pipes#PipeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pipes.types.pipe

PipeList: TypeAlias = list["capo_pipes.types.pipe.Pipe"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PipeList:
    import capo_pipes.types.pipe

    out: PipeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pipes.types.pipe._deserialize_json(item))
    return out
