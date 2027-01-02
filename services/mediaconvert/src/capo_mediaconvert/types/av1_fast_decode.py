"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Av1FastDecode``."""

from typing import Literal, TypeAlias, cast

"""Choose Enabled to limit the AV1 feature set that MediaConvert uses, which reduces the complexity of decoding your output in software. Keep the default value, Disabled, unless your playback devices need the simpler bitstream. Encoding with Fast decode is slightly slower and gives comparable video quality."""
Av1FastDecode: TypeAlias = Literal[
    "DISABLED",
    "ENABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Av1FastDecode) -> str:
    return value


def _deserialize_json(data: str) -> Av1FastDecode:
    return cast(Av1FastDecode, data)
