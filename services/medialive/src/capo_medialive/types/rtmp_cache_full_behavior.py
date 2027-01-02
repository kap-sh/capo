"""Generated from Smithy shape ``com.amazonaws.medialive#RtmpCacheFullBehavior``."""

from typing import Literal, TypeAlias, cast

"""Rtmp Cache Full Behavior"""
RtmpCacheFullBehavior: TypeAlias = Literal[
    "DISCONNECT_IMMEDIATELY",
    "WAIT_FOR_SERVER",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RtmpCacheFullBehavior) -> str:
    return value


def _deserialize_json(data: str) -> RtmpCacheFullBehavior:
    return cast(RtmpCacheFullBehavior, data)
