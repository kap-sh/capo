"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#CreateChannelContractResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.create_channel_contract_detail


class CreateChannelContractResponse(TypedDict, closed=True):
    channel_contract_detail: NotRequired[
        "capo_partnercentral_channel.types.create_channel_contract_detail.CreateChannelContractDetail"
    ]
    """<p>Details of the created channel contract.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CreateChannelContractResponse) -> dict:
    out: dict = {}
    if "channel_contract_detail" in value:
        import capo_partnercentral_channel.types.create_channel_contract_detail

        out["channelContractDetail"] = (
            capo_partnercentral_channel.types.create_channel_contract_detail.serialize_aws_json_1_0(
                value["channel_contract_detail"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> CreateChannelContractResponse:
    out: CreateChannelContractResponse = {}  # type: ignore[typeddict-item]
    if data.get("channelContractDetail") is not None:
        import capo_partnercentral_channel.types.create_channel_contract_detail

        out["channel_contract_detail"] = (
            capo_partnercentral_channel.types.create_channel_contract_detail.deserialize_aws_json_1_0(
                data["channelContractDetail"]
            )
        )
    return out
