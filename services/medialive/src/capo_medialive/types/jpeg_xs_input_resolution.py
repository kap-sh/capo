"""Generated from Smithy shape ``com.amazonaws.medialive#JpegXsInputResolution``."""

from typing import Literal, TypeAlias, cast

"""Maximum JPEG XS input resolution; HD is 720 to 1080 lines of vertical resolution"""
JpegXsInputResolution: TypeAlias = Literal["HD",]


# --- restJson1 ser/de ---
def serialize_json(value: JpegXsInputResolution) -> str:
    return value


def deserialize_json(data: str) -> JpegXsInputResolution:
    return cast(JpegXsInputResolution, data)
