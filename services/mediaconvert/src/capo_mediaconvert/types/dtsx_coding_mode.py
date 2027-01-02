"""Generated from Smithy shape ``com.amazonaws.mediaconvert#DtsxCodingMode``."""

from typing import Literal, TypeAlias, cast

"""DTS:X coding mode. Determines the number of input channels and the channel layout that the encoder emits. - CODING_MODE_5_1: 5.1 surround - CODING_MODE_5_1_4: 5.1.4 immersive"""
DtsxCodingMode: TypeAlias = Literal[
    "CODING_MODE_5_1",
    "CODING_MODE_5_1_4",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DtsxCodingMode) -> str:
    return value


def _deserialize_json(data: str) -> DtsxCodingMode:
    return cast(DtsxCodingMode, data)
