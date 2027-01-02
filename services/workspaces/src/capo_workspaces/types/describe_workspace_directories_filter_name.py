"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeWorkspaceDirectoriesFilterName``."""

from typing import Literal, TypeAlias

DescribeWorkspaceDirectoriesFilterName: TypeAlias = Literal[
    "USER_IDENTITY_TYPE",
    "WORKSPACE_TYPE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeWorkspaceDirectoriesFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeWorkspaceDirectoriesFilterName) -> str:
    return value
