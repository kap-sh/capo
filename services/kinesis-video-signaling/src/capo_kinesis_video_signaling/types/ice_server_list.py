"""Generated from Smithy shape ``com.amazonaws.kinesisvideosignaling#IceServerList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_video_signaling.types.ice_server

IceServerList: TypeAlias = list[
    "capo_kinesis_video_signaling.types.ice_server.IceServer"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IceServerList:
    import capo_kinesis_video_signaling.types.ice_server

    out: IceServerList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis_video_signaling.types.ice_server._deserialize_json(item)
        )
    return out
