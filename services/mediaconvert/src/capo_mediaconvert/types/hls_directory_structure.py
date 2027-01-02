"""Generated from Smithy shape ``com.amazonaws.mediaconvert#HlsDirectoryStructure``."""

from typing import Literal, TypeAlias, cast

"""Indicates whether segments should be placed in subdirectories."""
HlsDirectoryStructure: TypeAlias = Literal[
    "SINGLE_DIRECTORY",
    "SUBDIRECTORY_PER_STREAM",
]


# --- restJson1 ser/de ---
def _serialize_json(value: HlsDirectoryStructure) -> str:
    return value


def _deserialize_json(data: str) -> HlsDirectoryStructure:
    return cast(HlsDirectoryStructure, data)
