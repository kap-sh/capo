"""Generated from Smithy shape ``com.amazonaws.kinesisvideo#SingleMasterChannelEndpointConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_video.types.channel_role
    import capo_kinesis_video.types.list_of_protocols


class SingleMasterChannelEndpointConfiguration(TypedDict, closed=True):
    protocols: NotRequired["capo_kinesis_video.types.list_of_protocols.ListOfProtocols"]
    """<p>This property is used to determine the nature of communication over this <code>SINGLE_MASTER</code> signaling channel. If <code>WSS</code> is specified, this API returns a websocket endpoint. If <code>HTTPS</code> is specified, this API returns an <code>HTTPS</code> endpoint.</p>"""
    role: NotRequired["capo_kinesis_video.types.channel_role.ChannelRole"]
    """<p>This property is used to determine messaging permissions in this <code>SINGLE_MASTER</code> signaling channel. If <code>MASTER</code> is specified, this API returns an endpoint that a client can use to receive offers from and send answers to any of the viewers on this signaling channel. If <code>VIEWER</code> is specified, this API returns an endpoint that a client can use only to send offers to another <code>MASTER</code> client on this signaling channel. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SingleMasterChannelEndpointConfiguration) -> dict:
    out: dict = {}
    if "protocols" in value:
        import capo_kinesis_video.types.list_of_protocols

        out["Protocols"] = capo_kinesis_video.types.list_of_protocols._serialize_json(
            value["protocols"]
        )
    if "role" in value:
        import capo_kinesis_video.types.channel_role

        out["Role"] = capo_kinesis_video.types.channel_role._serialize_json(
            value["role"]
        )
    return out
