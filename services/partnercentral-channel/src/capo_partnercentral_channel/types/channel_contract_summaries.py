"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ChannelContractSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.channel_contract_summary

ChannelContractSummaries: TypeAlias = list[
    "capo_partnercentral_channel.types.channel_contract_summary.ChannelContractSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ChannelContractSummaries:
    import capo_partnercentral_channel.types.channel_contract_summary

    out: ChannelContractSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_channel.types.channel_contract_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: ChannelContractSummaries) -> list[Any]:
    import capo_partnercentral_channel.types.channel_contract_summary

    return [
        capo_partnercentral_channel.types.channel_contract_summary._redact_sensitive(
            item
        )
        for item in value
    ]
