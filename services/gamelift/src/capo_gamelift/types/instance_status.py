"""Generated from Smithy shape ``com.amazonaws.gamelift#InstanceStatus``."""

from typing import Literal, TypeAlias, cast

InstanceStatus: TypeAlias = Literal[
    "PENDING",
    "ACTIVE",
    "TERMINATING",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> InstanceStatus:
    return cast(InstanceStatus, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> InstanceStatus:
    return cast(InstanceStatus, data)
