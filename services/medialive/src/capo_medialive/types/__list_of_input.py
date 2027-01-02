"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfInput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.input

__listOfInput: TypeAlias = list["capo_medialive.types.input.Input"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfInput:
    import capo_medialive.types.input

    out: __listOfInput = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.input._deserialize_json(item))
    return out
