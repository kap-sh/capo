"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#CancelChannelContractResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.cancel_channel_contract_detail


class CancelChannelContractResponse(TypedDict, closed=True):
    channel_contract_detail: NotRequired[
        "capo_partnercentral_channel.types.cancel_channel_contract_detail.CancelChannelContractDetail"
    ]
    """<p>Details of the canceled channel contract.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CancelChannelContractResponse:
    out: CancelChannelContractResponse = {}  # type: ignore[typeddict-item]
    if data.get("channelContractDetail") is not None:
        import capo_partnercentral_channel.types.cancel_channel_contract_detail

        out["channel_contract_detail"] = (
            capo_partnercentral_channel.types.cancel_channel_contract_detail._deserialize_aws_json_1_0(
                data["channelContractDetail"]
            )
        )
    return out
