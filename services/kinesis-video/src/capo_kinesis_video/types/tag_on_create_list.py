"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#TagOnCreateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_video.types.tag

TagOnCreateList: TypeAlias = list["capo_kinesis_video.types.tag.Tag"]


# --- restJson1 ser/de ---
def _serialize_json(value: TagOnCreateList) -> list:
    import capo_kinesis_video.types.tag

    out: list = []
    for item in value:
        out.append(capo_kinesis_video.types.tag._serialize_json(item))
    return out
