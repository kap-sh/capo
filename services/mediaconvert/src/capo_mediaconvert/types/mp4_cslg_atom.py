"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Mp4CslgAtom``."""

from typing import Literal, TypeAlias, cast

"""When enabled, file composition times will start at zero, composition times in the 'ctts' (composition time to sample) box for B-frames will be negative, and a 'cslg' (composition shift least greatest) box will be included per 14496-1 amendment 1. This improves compatibility with Apple players and tools."""
Mp4CslgAtom: TypeAlias = Literal[
    "INCLUDE",
    "EXCLUDE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: Mp4CslgAtom) -> str:
    return value


def _deserialize_json(data: str) -> Mp4CslgAtom:
    return cast(Mp4CslgAtom, data)
