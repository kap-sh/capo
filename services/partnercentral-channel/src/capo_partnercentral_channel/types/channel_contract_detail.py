"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ChannelContractDetail``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.arn
    import capo_partnercentral_channel.types.cancellation_reason
    import capo_partnercentral_channel.types.catalog
    import capo_partnercentral_channel.types.channel_contract_details
    import capo_partnercentral_channel.types.channel_contract_id
    import capo_partnercentral_channel.types.channel_contract_status
    import capo_partnercentral_channel.types.channel_contract_type
    import capo_partnercentral_channel.types.date_time


class ChannelContractDetail(TypedDict, closed=True):
    id: "capo_partnercentral_channel.types.channel_contract_id.ChannelContractId"
    """<p>The unique identifier of the channel contract.</p>"""
    arn: "capo_partnercentral_channel.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the channel contract.</p>"""
    catalog: "capo_partnercentral_channel.types.catalog.Catalog"
    """<p>The catalog identifier associated with the channel contract.</p>"""
    contract_type: (
        "capo_partnercentral_channel.types.channel_contract_type.ChannelContractType"
    )
    """<p>The type of the channel contract.</p>"""
    status: "capo_partnercentral_channel.types.channel_contract_status.ChannelContractStatus"
    """<p>The current status of the channel contract.</p>"""
    created_at: "capo_partnercentral_channel.types.date_time.DateTime"
    """<p>The timestamp when the channel contract was created.</p>"""
    updated_at: "capo_partnercentral_channel.types.date_time.DateTime"
    """<p>The timestamp when the channel contract was last updated.</p>"""
    responded_at: NotRequired["capo_partnercentral_channel.types.date_time.DateTime"]
    """<p>The timestamp when the channel contract was accepted, if applicable.</p>"""
    cancellation_reason: NotRequired[
        "capo_partnercentral_channel.types.cancellation_reason.CancellationReason"
    ]
    """<p>The reason the channel contract was canceled, if one was provided.</p>"""
    details: "capo_partnercentral_channel.types.channel_contract_details.ChannelContractDetails"
    """<p>Type-specific details of the channel contract.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ChannelContractDetail) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["arn"] = value["arn"]
    out["catalog"] = value["catalog"]
    import capo_partnercentral_channel.types.channel_contract_type

    out["contractType"] = (
        capo_partnercentral_channel.types.channel_contract_type.serialize_aws_json_1_0(
            value["contract_type"]
        )
    )
    import capo_partnercentral_channel.types.channel_contract_status

    out["status"] = (
        capo_partnercentral_channel.types.channel_contract_status.serialize_aws_json_1_0(
            value["status"]
        )
    )
    import capo_partnercentral_channel.types.date_time

    out["createdAt"] = (
        capo_partnercentral_channel.types.date_time.serialize_aws_json_1_0(
            value["created_at"]
        )
    )
    import capo_partnercentral_channel.types.date_time

    out["updatedAt"] = (
        capo_partnercentral_channel.types.date_time.serialize_aws_json_1_0(
            value["updated_at"]
        )
    )
    if "responded_at" in value:
        import capo_partnercentral_channel.types.date_time

        out["respondedAt"] = (
            capo_partnercentral_channel.types.date_time.serialize_aws_json_1_0(
                value["responded_at"]
            )
        )
    if "cancellation_reason" in value:
        out["cancellationReason"] = value["cancellation_reason"]
    import capo_partnercentral_channel.types.channel_contract_details

    out["details"] = (
        capo_partnercentral_channel.types.channel_contract_details.serialize_aws_json_1_0(
            value["details"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> ChannelContractDetail:
    out: ChannelContractDetail = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("catalog") is not None:
        out["catalog"] = data["catalog"]
    else:
        out["catalog"] = ""
    if data.get("contractType") is not None:
        import capo_partnercentral_channel.types.channel_contract_type

        out["contract_type"] = (
            capo_partnercentral_channel.types.channel_contract_type.deserialize_aws_json_1_0(
                data["contractType"]
            )
        )
    else:
        import typing

        out["contract_type"] = typing.cast(
            "capo_partnercentral_channel.types.channel_contract_type.ChannelContractType",
            "",
        )
    if data.get("status") is not None:
        import capo_partnercentral_channel.types.channel_contract_status

        out["status"] = (
            capo_partnercentral_channel.types.channel_contract_status.deserialize_aws_json_1_0(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_partnercentral_channel.types.channel_contract_status.ChannelContractStatus",
            "",
        )
    if data.get("createdAt") is not None:
        import capo_partnercentral_channel.types.date_time

        out["created_at"] = (
            capo_partnercentral_channel.types.date_time.deserialize_aws_json_1_0(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_partnercentral_channel.types.date_time

        out["updated_at"] = (
            capo_partnercentral_channel.types.date_time.deserialize_aws_json_1_0(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("respondedAt") is not None:
        import capo_partnercentral_channel.types.date_time

        out["responded_at"] = (
            capo_partnercentral_channel.types.date_time.deserialize_aws_json_1_0(
                data["respondedAt"]
            )
        )
    if data.get("cancellationReason") is not None:
        out["cancellation_reason"] = data["cancellationReason"]
    if data.get("details") is not None:
        import capo_partnercentral_channel.types.channel_contract_details

        out["details"] = (
            capo_partnercentral_channel.types.channel_contract_details.deserialize_aws_json_1_0(
                data["details"]
            )
        )
    else:
        out["details"] = {"$unknown": {"name": ""}}
    return out


def redact_sensitive(value: ChannelContractDetail) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "details" in value:
        import capo_partnercentral_channel.types.channel_contract_details

        out["details"] = (
            capo_partnercentral_channel.types.channel_contract_details.redact_sensitive(
                value["details"]
            )
        )
    return out
