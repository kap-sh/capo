"""Generated from Smithy shape ``com.amazonaws.dlm#VariableTagsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dlm.types.tag

VariableTagsList: TypeAlias = list["capo_dlm.types.tag.Tag"]


# --- restJson1 ser/de ---
def _serialize_json(value: VariableTagsList) -> list:
    import capo_dlm.types.tag

    out: list = []
    for item in value:
        out.append(capo_dlm.types.tag._serialize_json(item))
    return out


def _deserialize_json(data: list) -> VariableTagsList:
    import capo_dlm.types.tag

    out: VariableTagsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dlm.types.tag._deserialize_json(item))
    return out
