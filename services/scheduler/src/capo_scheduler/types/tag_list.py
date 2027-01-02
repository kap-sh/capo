"""Generated from Smithy shape ``com.amazonaws.scheduler#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_scheduler.types.tag

TagList: TypeAlias = list["capo_scheduler.types.tag.Tag"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagList) -> list:
    import capo_scheduler.types.tag

    out: list = []
    for item in value:
        out.append(capo_scheduler.types.tag._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TagList:
    import capo_scheduler.types.tag

    out: TagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_scheduler.types.tag._deserialize_json(item))
    return out
