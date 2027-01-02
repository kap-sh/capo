"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ChannelContractStatusFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.channel_contract_status

ChannelContractStatusFilterList: TypeAlias = list[
    "capo_partnercentral_channel.types.channel_contract_status.ChannelContractStatus"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ChannelContractStatusFilterList) -> list:
    import capo_partnercentral_channel.types.channel_contract_status

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_channel.types.channel_contract_status._serialize_aws_json_1_0(
                item
            )
        )
    return out
