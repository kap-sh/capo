"""Generated from Smithy shape ``com.amazonaws.mediaconvert#XavcHdProfileTelecine``."""

from typing import Literal, TypeAlias, cast

"""Ignore this setting unless you set Frame rate (framerateNumerator divided by framerateDenominator) to 29.970. If your input framerate is 23.976, choose Hard. Otherwise, keep the default value None. For more information, see https://docs.aws.amazon.com/mediaconvert/latest/ug/working-with-telecine-and-inverse-telecine.html."""
XavcHdProfileTelecine: TypeAlias = Literal[
    "NONE",
    "HARD",
]


# --- restJson1 ser/de ---
def _serialize_json(value: XavcHdProfileTelecine) -> str:
    return value


def _deserialize_json(data: str) -> XavcHdProfileTelecine:
    return cast(XavcHdProfileTelecine, data)
