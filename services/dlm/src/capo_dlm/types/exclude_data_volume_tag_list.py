"""Generated from Smithy shape ``com.amazonaws.dlm#ExcludeDataVolumeTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dlm.types.tag

ExcludeDataVolumeTagList: TypeAlias = list["capo_dlm.types.tag.Tag"]


# --- restJson1 ser/de ---
def _serialize_json(value: ExcludeDataVolumeTagList) -> list:
    import capo_dlm.types.tag

    out: list = []
    for item in value:
        out.append(capo_dlm.types.tag._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ExcludeDataVolumeTagList:
    import capo_dlm.types.tag

    out: ExcludeDataVolumeTagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dlm.types.tag._deserialize_json(item))
    return out
