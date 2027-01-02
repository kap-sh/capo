"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeWorkspaceDirectoriesFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.describe_workspace_directories_filter

DescribeWorkspaceDirectoriesFilterList: TypeAlias = list[
    "capo_workspaces.types.describe_workspace_directories_filter.DescribeWorkspaceDirectoriesFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeWorkspaceDirectoriesFilterList) -> list:
    import capo_workspaces.types.describe_workspace_directories_filter

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.describe_workspace_directories_filter._serialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeWorkspaceDirectoriesFilterList) -> list:
    import capo_workspaces.types.describe_workspace_directories_filter

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.describe_workspace_directories_filter._serialize_cbor(
                item
            )
        )
    return out
