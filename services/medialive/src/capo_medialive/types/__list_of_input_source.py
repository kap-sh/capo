"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfInputSource``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.input_source

__listOfInputSource: TypeAlias = list["capo_medialive.types.input_source.InputSource"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfInputSource:
    import capo_medialive.types.input_source

    out: __listOfInputSource = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.input_source._deserialize_json(item))
    return out
