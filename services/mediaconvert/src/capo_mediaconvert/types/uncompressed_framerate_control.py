"""Generated from Smithy shape ``com.amazonaws.mediaconvert#UncompressedFramerateControl``."""

from typing import Literal, TypeAlias, cast

"""Use the Framerate setting to specify the frame rate for this output. If you want to keep the same frame rate as the input video, choose Follow source. If you want to do frame rate conversion, choose a frame rate from the dropdown list or choose Custom. The framerates shown in the dropdown list are decimal approximations of fractions. If you choose Custom, specify your frame rate as a fraction."""
UncompressedFramerateControl: TypeAlias = Literal[
    "INITIALIZE_FROM_SOURCE",
    "SPECIFIED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UncompressedFramerateControl) -> str:
    return value


def _deserialize_json(data: str) -> UncompressedFramerateControl:
    return cast(UncompressedFramerateControl, data)
