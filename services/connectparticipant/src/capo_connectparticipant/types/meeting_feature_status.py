"""Generated from Smithy shape ``com.amazonaws.connectparticipant#MeetingFeatureStatus``."""

from typing import Literal, TypeAlias, cast

MeetingFeatureStatus: TypeAlias = Literal[
    "AVAILABLE",
    "UNAVAILABLE",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> MeetingFeatureStatus:
    return cast(MeetingFeatureStatus, data)
