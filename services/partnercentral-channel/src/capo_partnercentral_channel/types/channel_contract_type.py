"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ChannelContractType``."""

from typing import Literal, TypeAlias, cast

ChannelContractType: TypeAlias = Literal["MANAGED_SERVICES_ATTESTATION",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ChannelContractType) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ChannelContractType:
    return cast(ChannelContractType, data)
