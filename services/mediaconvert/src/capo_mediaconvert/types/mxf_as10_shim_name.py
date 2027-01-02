"""Generated from Smithy shape ``com.amazonaws.mediaconvert#MxfAs10ShimName``."""

from typing import Literal, TypeAlias, cast

"""Specify the AMWA AS-10 shim (constraint set) for this output. HIGH_HD_2014 is the only supported shim."""
MxfAs10ShimName: TypeAlias = Literal["HIGH_HD_2014",]


# --- restJson1 ser/de ---
def _serialize_json(value: MxfAs10ShimName) -> str:
    return value


def _deserialize_json(data: str) -> MxfAs10ShimName:
    return cast(MxfAs10ShimName, data)
