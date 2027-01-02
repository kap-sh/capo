"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeWorkspaceDirectoriesFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.describe_workspace_directories_filter_value

DescribeWorkspaceDirectoriesFilterValues: TypeAlias = list[
    "capo_workspaces.types.describe_workspace_directories_filter_value.DescribeWorkspaceDirectoriesFilterValue"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeWorkspaceDirectoriesFilterValues) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeWorkspaceDirectoriesFilterValues) -> list:
    return list(value)
