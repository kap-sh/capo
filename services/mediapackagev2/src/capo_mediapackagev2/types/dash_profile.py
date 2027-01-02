"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#DashProfile``."""

from typing import Literal, TypeAlias, cast

DashProfile: TypeAlias = Literal["DVB_DASH",]


# --- restJson1 ser/de ---
def _serialize_json(value: DashProfile) -> str:
    return value


def _deserialize_json(data: str) -> DashProfile:
    return cast(DashProfile, data)
