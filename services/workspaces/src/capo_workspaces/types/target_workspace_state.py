"""Generated from Smithy shape ``com.amazonaws.workspaces#TargetWorkspaceState``."""

from typing import Literal, TypeAlias

TargetWorkspaceState: TypeAlias = Literal[
    "AVAILABLE",
    "ADMIN_MAINTENANCE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TargetWorkspaceState) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TargetWorkspaceState) -> str:
    return value
