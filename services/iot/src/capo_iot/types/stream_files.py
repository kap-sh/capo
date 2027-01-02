"""Generated from Smithy shape ``com.amazonaws.iot#StreamFiles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.stream_file

StreamFiles: TypeAlias = list["capo_iot.types.stream_file.StreamFile"]


# --- restJson1 ser/de ---
def _serialize_json(value: StreamFiles) -> list:
    import capo_iot.types.stream_file

    out: list = []
    for item in value:
        out.append(capo_iot.types.stream_file._serialize_json(item))
    return out


def _deserialize_json(data: list) -> StreamFiles:
    import capo_iot.types.stream_file

    out: StreamFiles = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.stream_file._deserialize_json(item))
    return out
