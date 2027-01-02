"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceImageRequiredTenancy``."""

from typing import Literal, TypeAlias, cast

WorkspaceImageRequiredTenancy: TypeAlias = Literal[
    "DEFAULT",
    "DEDICATED",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> WorkspaceImageRequiredTenancy:
    return cast(WorkspaceImageRequiredTenancy, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> WorkspaceImageRequiredTenancy:
    return cast(WorkspaceImageRequiredTenancy, data)
