"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticRuntimeStatus``."""

from typing import Literal, TypeAlias, cast

AgenticRuntimeStatus: TypeAlias = Literal[
    "AVAILABLE",
    "PENDING",
    "IMPAIRED",
    "ERROR",
    "UNKNOWN",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> AgenticRuntimeStatus:
    return cast(AgenticRuntimeStatus, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> AgenticRuntimeStatus:
    return cast(AgenticRuntimeStatus, data)
