"""Generated from Smithy shape ``com.amazonaws.kinesisvideosignaling#GetIceServerConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video_signaling.types.ice_server_list


class GetIceServerConfigResponse(TypedDict, closed=True):
    ice_server_list: NotRequired[
        "capo_kinesis_video_signaling.types.ice_server_list.IceServerList"
    ]
    """<p>The list of ICE server information objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetIceServerConfigResponse:
    out: GetIceServerConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("IceServerList") is not None:
        import capo_kinesis_video_signaling.types.ice_server_list

        out["ice_server_list"] = (
            capo_kinesis_video_signaling.types.ice_server_list._deserialize_json(
                data["IceServerList"]
            )
        )
    return out
