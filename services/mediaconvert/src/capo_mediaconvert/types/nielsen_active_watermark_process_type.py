"""Generated from Smithy shape ``com.amazonaws.mediaconvert#NielsenActiveWatermarkProcessType``."""

from typing import Literal, TypeAlias, cast

"""Choose the type of Nielsen watermarks that you want in your outputs. When you choose NAES 2 and NW, you must provide a value for the setting SID. When you choose CBET, you must provide a value for the setting CSID. When you choose NAES 2, NW, and CBET, you must provide values for both of these settings."""
NielsenActiveWatermarkProcessType: TypeAlias = Literal[
    "NAES2_AND_NW",
    "CBET",
    "NAES2_AND_NW_AND_CBET",
]


# --- restJson1 ser/de ---
def _serialize_json(value: NielsenActiveWatermarkProcessType) -> str:
    return value


def _deserialize_json(data: str) -> NielsenActiveWatermarkProcessType:
    return cast(NielsenActiveWatermarkProcessType, data)
