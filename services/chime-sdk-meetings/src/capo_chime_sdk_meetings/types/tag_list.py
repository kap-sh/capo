"""Generated from Smithy shape ``com.amazonaws.chimesdkmeetings#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_meetings.types.tag

TagList: TypeAlias = list["capo_chime_sdk_meetings.types.tag.Tag"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagList) -> list:
    import capo_chime_sdk_meetings.types.tag

    out: list = []
    for item in value:
        out.append(capo_chime_sdk_meetings.types.tag._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TagList:
    import capo_chime_sdk_meetings.types.tag

    out: TagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime_sdk_meetings.types.tag._deserialize_json(item))
    return out
