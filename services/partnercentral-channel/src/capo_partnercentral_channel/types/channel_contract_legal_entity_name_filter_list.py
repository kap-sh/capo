"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ChannelContractLegalEntityNameFilterList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.channel_contract_legal_entity_name

ChannelContractLegalEntityNameFilterList: TypeAlias = list[
    "capo_partnercentral_channel.types.channel_contract_legal_entity_name.ChannelContractLegalEntityName"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ChannelContractLegalEntityNameFilterList) -> list:
    return list(value)


def _redact_sensitive(value: ChannelContractLegalEntityNameFilterList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
