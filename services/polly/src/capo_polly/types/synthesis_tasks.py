"""Generated from Smithy shape ``com.amazonaws.polly#SynthesisTasks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_polly.types.synthesis_task

SynthesisTasks: TypeAlias = list["capo_polly.types.synthesis_task.SynthesisTask"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> SynthesisTasks:
    import capo_polly.types.synthesis_task

    out: SynthesisTasks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_polly.types.synthesis_task.deserialize_json(item))
    return out
