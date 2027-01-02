"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#TargetFrames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.target_frame

TargetFrames: TypeAlias = list["capo_codeguruprofiler.types.target_frame.TargetFrame"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TargetFrames:
    import capo_codeguruprofiler.types.target_frame

    out: TargetFrames = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeguruprofiler.types.target_frame._deserialize_json(item))
    return out
