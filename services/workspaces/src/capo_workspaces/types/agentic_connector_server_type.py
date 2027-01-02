"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnectorServerType``."""

from typing import Literal, TypeAlias, cast

AgenticConnectorServerType: TypeAlias = Literal[
    "HOSTED",
    "LOCAL",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> AgenticConnectorServerType:
    return cast(AgenticConnectorServerType, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> AgenticConnectorServerType:
    return cast(AgenticConnectorServerType, data)
