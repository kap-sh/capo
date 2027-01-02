"""Generated from Smithy shape ``com.amazonaws.connect#Recordings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.recording_info

Recordings: TypeAlias = list["capo_connect.types.recording_info.RecordingInfo"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Recordings:
    import capo_connect.types.recording_info

    out: Recordings = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.recording_info._deserialize_json(item))
    return out
