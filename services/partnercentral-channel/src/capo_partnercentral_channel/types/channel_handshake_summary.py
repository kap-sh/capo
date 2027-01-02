"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ChannelHandshakeSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.account_id
    import capo_partnercentral_channel.types.arn
    import capo_partnercentral_channel.types.associated_resource_id
    import capo_partnercentral_channel.types.catalog
    import capo_partnercentral_channel.types.channel_handshake_id
    import capo_partnercentral_channel.types.date_time
    import capo_partnercentral_channel.types.handshake_detail
    import capo_partnercentral_channel.types.handshake_status
    import capo_partnercentral_channel.types.handshake_type
    import capo_partnercentral_channel.types.partner_profile_display_name


class ChannelHandshakeSummary(TypedDict, closed=True):
    id: NotRequired[
        "capo_partnercentral_channel.types.channel_handshake_id.ChannelHandshakeId"
    ]
    """<p>The unique identifier of the handshake.</p>"""
    arn: NotRequired["capo_partnercentral_channel.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the handshake.</p>"""
    catalog: NotRequired["capo_partnercentral_channel.types.catalog.Catalog"]
    """<p>The catalog identifier associated with the handshake.</p>"""
    handshake_type: NotRequired[
        "capo_partnercentral_channel.types.handshake_type.HandshakeType"
    ]
    """<p>The type of the handshake.</p>"""
    owner_account_id: NotRequired[
        "capo_partnercentral_channel.types.account_id.AccountId"
    ]
    """<p>The AWS account ID of the handshake owner.</p>"""
    sender_account_id: NotRequired[
        "capo_partnercentral_channel.types.account_id.AccountId"
    ]
    """<p>The AWS account ID of the handshake sender.</p>"""
    sender_display_name: NotRequired[
        "capo_partnercentral_channel.types.partner_profile_display_name.PartnerProfileDisplayName"
    ]
    """<p>The display name of the handshake sender.</p>"""
    receiver_account_id: NotRequired[
        "capo_partnercentral_channel.types.account_id.AccountId"
    ]
    """<p>The AWS account ID of the handshake receiver.</p>"""
    associated_resource_id: NotRequired[
        "capo_partnercentral_channel.types.associated_resource_id.AssociatedResourceId"
    ]
    """<p>The identifier of the resource associated with the handshake.</p>"""
    detail: NotRequired[
        "capo_partnercentral_channel.types.handshake_detail.HandshakeDetail"
    ]
    """<p>Detailed information about the handshake.</p>"""
    created_at: NotRequired["capo_partnercentral_channel.types.date_time.DateTime"]
    """<p>The timestamp when the handshake was created.</p>"""
    updated_at: NotRequired["capo_partnercentral_channel.types.date_time.DateTime"]
    """<p>The timestamp when the handshake was last updated.</p>"""
    status: NotRequired[
        "capo_partnercentral_channel.types.handshake_status.HandshakeStatus"
    ]
    """<p>The current status of the handshake.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ChannelHandshakeSummary:
    out: ChannelHandshakeSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("catalog") is not None:
        out["catalog"] = data["catalog"]
    if data.get("handshakeType") is not None:
        import capo_partnercentral_channel.types.handshake_type

        out["handshake_type"] = (
            capo_partnercentral_channel.types.handshake_type._deserialize_aws_json_1_0(
                data["handshakeType"]
            )
        )
    if data.get("ownerAccountId") is not None:
        out["owner_account_id"] = data["ownerAccountId"]
    if data.get("senderAccountId") is not None:
        out["sender_account_id"] = data["senderAccountId"]
    if data.get("senderDisplayName") is not None:
        out["sender_display_name"] = data["senderDisplayName"]
    if data.get("receiverAccountId") is not None:
        out["receiver_account_id"] = data["receiverAccountId"]
    if data.get("associatedResourceId") is not None:
        out["associated_resource_id"] = data["associatedResourceId"]
    if data.get("detail") is not None:
        import capo_partnercentral_channel.types.handshake_detail

        out["detail"] = (
            capo_partnercentral_channel.types.handshake_detail._deserialize_aws_json_1_0(
                data["detail"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_partnercentral_channel.types.date_time

        out["created_at"] = (
            capo_partnercentral_channel.types.date_time._deserialize_aws_json_1_0(
                data["createdAt"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_partnercentral_channel.types.date_time

        out["updated_at"] = (
            capo_partnercentral_channel.types.date_time._deserialize_aws_json_1_0(
                data["updatedAt"]
            )
        )
    if data.get("status") is not None:
        import capo_partnercentral_channel.types.handshake_status

        out["status"] = (
            capo_partnercentral_channel.types.handshake_status._deserialize_aws_json_1_0(
                data["status"]
            )
        )
    return out
