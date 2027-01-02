"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ChannelContractStatus``."""

from typing import Literal, TypeAlias, cast

ChannelContractStatus: TypeAlias = Literal[
    "PENDING",
    "ACCEPTED",
    "EXPIRED",
    "CANCELED",
    "INACTIVE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ChannelContractStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ChannelContractStatus:
    return cast(ChannelContractStatus, data)
