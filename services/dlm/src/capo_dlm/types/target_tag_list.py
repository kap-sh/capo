"""Generated from Smithy shape ``com.amazonaws.dlm#TargetTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dlm.types.tag

TargetTagList: TypeAlias = list["capo_dlm.types.tag.Tag"]


# --- restJson1 ser/de ---
def _serialize_json(value: TargetTagList) -> list:
    import capo_dlm.types.tag

    out: list = []
    for item in value:
        out.append(capo_dlm.types.tag._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TargetTagList:
    import capo_dlm.types.tag

    out: TargetTagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dlm.types.tag._deserialize_json(item))
    return out
