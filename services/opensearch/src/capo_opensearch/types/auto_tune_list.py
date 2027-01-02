"""Generated from Smithy shape ``com.amazonaws.opensearch#AutoTuneList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.auto_tune

AutoTuneList: TypeAlias = list["capo_opensearch.types.auto_tune.AutoTune"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AutoTuneList:
    import capo_opensearch.types.auto_tune

    out: AutoTuneList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.auto_tune._deserialize_json(item))
    return out
