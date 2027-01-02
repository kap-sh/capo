"""Generated from Smithy shape ``com.amazonaws.apprunner#ConnectionStatus``."""

from typing import Literal, TypeAlias, cast

ConnectionStatus: TypeAlias = Literal[
    "PENDING_HANDSHAKE",
    "AVAILABLE",
    "ERROR",
    "DELETED",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> ConnectionStatus:
    return cast(ConnectionStatus, data)
