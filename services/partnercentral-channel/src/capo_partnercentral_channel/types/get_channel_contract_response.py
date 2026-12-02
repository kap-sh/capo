"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#GetChannelContractResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.channel_contract_detail


class GetChannelContractResponse(TypedDict, closed=True):
    channel_contract_detail: NotRequired[
        "capo_partnercentral_channel.types.channel_contract_detail.ChannelContractDetail"
    ]
    """<p>Details of the requested channel contract.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetChannelContractResponse) -> dict:
    out: dict = {}
    if "channel_contract_detail" in value:
        import capo_partnercentral_channel.types.channel_contract_detail

        out["channelContractDetail"] = (
            capo_partnercentral_channel.types.channel_contract_detail.serialize_aws_json_1_0(
                value["channel_contract_detail"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetChannelContractResponse:
    out: GetChannelContractResponse = {}  # type: ignore[typeddict-item]
    if data.get("channelContractDetail") is not None:
        import capo_partnercentral_channel.types.channel_contract_detail

        out["channel_contract_detail"] = (
            capo_partnercentral_channel.types.channel_contract_detail.deserialize_aws_json_1_0(
                data["channelContractDetail"]
            )
        )
    return out


def redact_sensitive(value: GetChannelContractResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "channel_contract_detail" in value:
        import capo_partnercentral_channel.types.channel_contract_detail

        out["channel_contract_detail"] = (
            capo_partnercentral_channel.types.channel_contract_detail.redact_sensitive(
                value["channel_contract_detail"]
            )
        )
    return out
