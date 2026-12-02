"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#CancelChannelContractDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.arn
    import capo_partnercentral_channel.types.cancellation_reason
    import capo_partnercentral_channel.types.channel_contract_id
    import capo_partnercentral_channel.types.channel_contract_status


class CancelChannelContractDetail(TypedDict, closed=True):
    id: NotRequired[
        "capo_partnercentral_channel.types.channel_contract_id.ChannelContractId"
    ]
    """<p>The unique identifier of the canceled channel contract.</p>"""
    arn: NotRequired["capo_partnercentral_channel.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the canceled channel contract.</p>"""
    status: NotRequired[
        "capo_partnercentral_channel.types.channel_contract_status.ChannelContractStatus"
    ]
    """<p>The current status of the canceled channel contract.</p>"""
    cancellation_reason: NotRequired[
        "capo_partnercentral_channel.types.cancellation_reason.CancellationReason"
    ]
    """<p>The reason the channel contract was canceled, if one was provided.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CancelChannelContractDetail) -> dict:
    out: dict = {}
    if "id" in value:
        out["id"] = value["id"]
    if "arn" in value:
        out["arn"] = value["arn"]
    if "status" in value:
        import capo_partnercentral_channel.types.channel_contract_status

        out["status"] = (
            capo_partnercentral_channel.types.channel_contract_status.serialize_aws_json_1_0(
                value["status"]
            )
        )
    if "cancellation_reason" in value:
        out["cancellationReason"] = value["cancellation_reason"]
    return out


def deserialize_aws_json_1_0(data: dict) -> CancelChannelContractDetail:
    out: CancelChannelContractDetail = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("status") is not None:
        import capo_partnercentral_channel.types.channel_contract_status

        out["status"] = (
            capo_partnercentral_channel.types.channel_contract_status.deserialize_aws_json_1_0(
                data["status"]
            )
        )
    if data.get("cancellationReason") is not None:
        out["cancellation_reason"] = data["cancellationReason"]
    return out
