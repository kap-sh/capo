"""Generated from Smithy shape ``com.amazonaws.codestarconnections#RepositorySyncStatus``."""

from typing import Literal, TypeAlias, cast

RepositorySyncStatus: TypeAlias = Literal[
    "FAILED",
    "INITIATED",
    "IN_PROGRESS",
    "SUCCEEDED",
    "QUEUED",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> RepositorySyncStatus:
    return cast(RepositorySyncStatus, data)
