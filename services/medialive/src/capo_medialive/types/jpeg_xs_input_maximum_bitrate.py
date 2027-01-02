"""Generated from Smithy shape ``com.amazonaws.medialive#JpegXsInputMaximumBitrate``."""

from typing import Literal, TypeAlias, cast

"""The maximum bitrate of a JPEG XS input, in megabits per second. MAX_500_MBPS is 500 Mbps."""
JpegXsInputMaximumBitrate: TypeAlias = Literal["MAX_500_MBPS",]


# --- restJson1 ser/de ---
def _serialize_json(value: JpegXsInputMaximumBitrate) -> str:
    return value


def _deserialize_json(data: str) -> JpegXsInputMaximumBitrate:
    return cast(JpegXsInputMaximumBitrate, data)
