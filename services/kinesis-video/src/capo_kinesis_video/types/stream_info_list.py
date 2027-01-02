"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#StreamInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_video.types.stream_info

StreamInfoList: TypeAlias = list["capo_kinesis_video.types.stream_info.StreamInfo"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StreamInfoList:
    import capo_kinesis_video.types.stream_info

    out: StreamInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kinesis_video.types.stream_info._deserialize_json(item))
    return out
