"""Generated from Smithy shape ``com.amazonaws.connect#RealTimeContactAnalysisSupportedChannel``."""

from typing import Literal, TypeAlias, cast

RealTimeContactAnalysisSupportedChannel: TypeAlias = Literal[
    "VOICE",
    "CHAT",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> RealTimeContactAnalysisSupportedChannel:
    return cast(RealTimeContactAnalysisSupportedChannel, data)
