"""Generated from Smithy shape ``com.amazonaws.medialive#JpegXsInputMaximumBitrate``."""

from typing import Literal, TypeAlias, cast

"""Maximum JPEG XS input bitrate in megabits per second"""
JpegXsInputMaximumBitrate: TypeAlias = Literal["MAX_500_MBPS",]


# --- restJson1 ser/de ---
def serialize_json(value: JpegXsInputMaximumBitrate) -> str:
    return value


def deserialize_json(data: str) -> JpegXsInputMaximumBitrate:
    return cast(JpegXsInputMaximumBitrate, data)
