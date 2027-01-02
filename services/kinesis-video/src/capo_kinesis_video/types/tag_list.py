"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_video.types.tag

TagList: TypeAlias = list["capo_kinesis_video.types.tag.Tag"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagList) -> list:
    import capo_kinesis_video.types.tag

    out: list = []
    for item in value:
        out.append(capo_kinesis_video.types.tag._serialize_json(item))
    return out
