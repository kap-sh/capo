"""Generated from Smithy shape ``com.amazonaws.medialive#JpegXsInputResolution``."""

from typing import Literal, TypeAlias, cast

"""The maximum resolution of a JPEG XS input. HD is 720 to 1080 lines of vertical resolution."""
JpegXsInputResolution: TypeAlias = Literal["HD",]


# --- restJson1 ser/de ---
def _serialize_json(value: JpegXsInputResolution) -> str:
    return value


def _deserialize_json(data: str) -> JpegXsInputResolution:
    return cast(JpegXsInputResolution, data)
