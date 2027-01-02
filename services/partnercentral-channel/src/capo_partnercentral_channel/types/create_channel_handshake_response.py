"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#CreateChannelHandshakeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.create_channel_handshake_detail


class CreateChannelHandshakeResponse(TypedDict, closed=True):
    channel_handshake_detail: NotRequired[
        "capo_partnercentral_channel.types.create_channel_handshake_detail.CreateChannelHandshakeDetail"
    ]
    """<p>Details of the created channel handshake.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateChannelHandshakeResponse:
    out: CreateChannelHandshakeResponse = {}  # type: ignore[typeddict-item]
    if data.get("channelHandshakeDetail") is not None:
        import capo_partnercentral_channel.types.create_channel_handshake_detail

        out["channel_handshake_detail"] = (
            capo_partnercentral_channel.types.create_channel_handshake_detail._deserialize_aws_json_1_0(
                data["channelHandshakeDetail"]
            )
        )
    return out
