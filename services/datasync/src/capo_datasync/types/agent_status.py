"""Generated from Smithy shape ``com.amazonaws.datasync#AgentStatus``."""

from typing import Literal, TypeAlias, cast

AgentStatus: TypeAlias = Literal[
    "ONLINE",
    "OFFLINE",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> AgentStatus:
    return cast(AgentStatus, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> AgentStatus:
    return cast(AgentStatus, data)
