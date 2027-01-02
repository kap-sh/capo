"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#AcceptChannelHandshakeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.accept_channel_handshake_detail


class AcceptChannelHandshakeResponse(TypedDict, closed=True):
    channel_handshake_detail: NotRequired[
        "capo_partnercentral_channel.types.accept_channel_handshake_detail.AcceptChannelHandshakeDetail"
    ]
    """<p>Details of the accepted channel handshake.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AcceptChannelHandshakeResponse:
    out: AcceptChannelHandshakeResponse = {}  # type: ignore[typeddict-item]
    if data.get("channelHandshakeDetail") is not None:
        import capo_partnercentral_channel.types.accept_channel_handshake_detail

        out["channel_handshake_detail"] = (
            capo_partnercentral_channel.types.accept_channel_handshake_detail._deserialize_aws_json_1_0(
                data["channelHandshakeDetail"]
            )
        )
    return out
