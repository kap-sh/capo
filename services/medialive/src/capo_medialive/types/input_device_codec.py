"""Generated from Smithy shape ``com.amazonaws.medialive#InputDeviceCodec``."""

from typing import Literal, TypeAlias, cast

"""The codec to use on the video that the device produces."""
InputDeviceCodec: TypeAlias = Literal[
    "HEVC",
    "AVC",
]


# --- restJson1 ser/de ---
def _serialize_json(value: InputDeviceCodec) -> str:
    return value


def _deserialize_json(data: str) -> InputDeviceCodec:
    return cast(InputDeviceCodec, data)
