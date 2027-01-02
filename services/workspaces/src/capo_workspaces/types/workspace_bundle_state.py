"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceBundleState``."""

from typing import Literal, TypeAlias, cast

WorkspaceBundleState: TypeAlias = Literal[
    "AVAILABLE",
    "PENDING",
    "ERROR",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> WorkspaceBundleState:
    return cast(WorkspaceBundleState, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> WorkspaceBundleState:
    return cast(WorkspaceBundleState, data)
