"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeWorkspacesPoolsFilterOperator``."""

from typing import Literal, TypeAlias

DescribeWorkspacesPoolsFilterOperator: TypeAlias = Literal[
    "EQUALS",
    "NOTEQUALS",
    "CONTAINS",
    "NOTCONTAINS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeWorkspacesPoolsFilterOperator) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeWorkspacesPoolsFilterOperator) -> str:
    return value
