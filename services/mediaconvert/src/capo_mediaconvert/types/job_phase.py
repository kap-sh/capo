"""Generated from Smithy shape ``com.amazonaws.mediaconvert#JobPhase``."""

from typing import Literal, TypeAlias, cast

"""A job's phase can be PROBING, TRANSCODING OR UPLOADING"""
JobPhase: TypeAlias = Literal[
    "PROBING",
    "TRANSCODING",
    "UPLOADING",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> JobPhase:
    return cast(JobPhase, data)
