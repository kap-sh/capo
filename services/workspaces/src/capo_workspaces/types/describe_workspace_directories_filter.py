"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeWorkspaceDirectoriesFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.describe_workspace_directories_filter_name
    import capo_workspaces.types.describe_workspace_directories_filter_values


class DescribeWorkspaceDirectoriesFilter(TypedDict, closed=True):
    name: "capo_workspaces.types.describe_workspace_directories_filter_name.DescribeWorkspaceDirectoriesFilterName"
    """<p>The name of the WorkSpaces to filter.</p>"""
    values: "capo_workspaces.types.describe_workspace_directories_filter_values.DescribeWorkspaceDirectoriesFilterValues"
    """<p>The values for filtering WorkSpaces</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeWorkspaceDirectoriesFilter) -> dict:
    out: dict = {}
    import capo_workspaces.types.describe_workspace_directories_filter_name

    out["Name"] = (
        capo_workspaces.types.describe_workspace_directories_filter_name._serialize_aws_json_1_1(
            value["name"]
        )
    )
    import capo_workspaces.types.describe_workspace_directories_filter_values

    out["Values"] = (
        capo_workspaces.types.describe_workspace_directories_filter_values._serialize_aws_json_1_1(
            value["values"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeWorkspaceDirectoriesFilter) -> dict:
    out: dict = {}
    import capo_workspaces.types.describe_workspace_directories_filter_name

    out["Name"] = (
        capo_workspaces.types.describe_workspace_directories_filter_name._serialize_cbor(
            value["name"]
        )
    )
    import capo_workspaces.types.describe_workspace_directories_filter_values

    out["Values"] = (
        capo_workspaces.types.describe_workspace_directories_filter_values._serialize_cbor(
            value["values"]
        )
    )
    return out
