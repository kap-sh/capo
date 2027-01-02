"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#UploaderStatus``."""

from typing import Literal, TypeAlias, cast

UploaderStatus: TypeAlias = Literal[
    "SUCCESS",
    "USER_ERROR",
    "SYSTEM_ERROR",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> UploaderStatus:
    return cast(UploaderStatus, data)
