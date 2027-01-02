"""Generated from Smithy shape ``com.amazonaws.kinesisvideoarchivedmedia#ContainerFormat``."""

from typing import Literal, TypeAlias

ContainerFormat: TypeAlias = Literal[
    "FRAGMENTED_MP4",
    "MPEG_TS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ContainerFormat) -> str:
    return value
