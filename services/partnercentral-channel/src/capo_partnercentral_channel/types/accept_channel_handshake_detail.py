"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#AcceptChannelHandshakeDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.arn
    import capo_partnercentral_channel.types.channel_handshake_id
    import capo_partnercentral_channel.types.handshake_status


class AcceptChannelHandshakeDetail(TypedDict, closed=True):
    id: NotRequired[
        "capo_partnercentral_channel.types.channel_handshake_id.ChannelHandshakeId"
    ]
    """<p>The unique identifier of the accepted handshake.</p>"""
    arn: NotRequired["capo_partnercentral_channel.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the accepted handshake.</p>"""
    status: NotRequired[
        "capo_partnercentral_channel.types.handshake_status.HandshakeStatus"
    ]
    """<p>The current status of the accepted handshake.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AcceptChannelHandshakeDetail:
    out: AcceptChannelHandshakeDetail = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("status") is not None:
        import capo_partnercentral_channel.types.handshake_status

        out["status"] = (
            capo_partnercentral_channel.types.handshake_status._deserialize_aws_json_1_0(
                data["status"]
            )
        )
    return out
