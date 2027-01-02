"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeWorkspacesPoolsFilterName``."""

from typing import Literal, TypeAlias

DescribeWorkspacesPoolsFilterName: TypeAlias = Literal["PoolName",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeWorkspacesPoolsFilterName) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeWorkspacesPoolsFilterName) -> str:
    return value
