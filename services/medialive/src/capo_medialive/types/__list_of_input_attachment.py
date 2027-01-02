"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfInputAttachment``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.input_attachment

__listOfInputAttachment: TypeAlias = list[
    "capo_medialive.types.input_attachment.InputAttachment"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfInputAttachment) -> list:
    import capo_medialive.types.input_attachment

    out: list = []
    for item in value:
        out.append(capo_medialive.types.input_attachment._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfInputAttachment:
    import capo_medialive.types.input_attachment

    out: __listOfInputAttachment = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.input_attachment._deserialize_json(item))
    return out
