"""Generated from Smithy shape ``com.amazonaws.mediaconnect#__listOfOutput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.output

__listOfOutput: TypeAlias = list["capo_mediaconnect.types.output.Output"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfOutput:
    import capo_mediaconnect.types.output

    out: __listOfOutput = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconnect.types.output._deserialize_json(item))
    return out
