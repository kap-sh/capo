"""Generated from Smithy shape ``com.amazonaws.polly#EngineList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_polly.types.engine

EngineList: TypeAlias = list["capo_polly.types.engine.Engine"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EngineList:
    import capo_polly.types.engine

    out: EngineList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_polly.types.engine._deserialize_json(item))
    return out
