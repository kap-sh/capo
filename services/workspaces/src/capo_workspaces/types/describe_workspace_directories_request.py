"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeWorkspaceDirectoriesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.describe_workspace_directories_filter_list
    import capo_workspaces.types.directory_id_list
    import capo_workspaces.types.limit
    import capo_workspaces.types.pagination_token
    import capo_workspaces.types.workspace_directory_name_list


class DescribeWorkspaceDirectoriesRequest(TypedDict, closed=True):
    directory_ids: NotRequired[
        "capo_workspaces.types.directory_id_list.DirectoryIdList"
    ]
    """<p>The identifiers of the directories. If the value is null, all directories are retrieved.</p>"""
    workspace_directory_names: NotRequired[
        "capo_workspaces.types.workspace_directory_name_list.WorkspaceDirectoryNameList"
    ]
    """<p>The names of the WorkSpace directories.</p>"""
    limit: NotRequired["capo_workspaces.types.limit.Limit"]
    """<p>The maximum number of directories to return.</p>"""
    next_token: NotRequired["capo_workspaces.types.pagination_token.PaginationToken"]
    """<p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>"""
    filters: NotRequired[
        "capo_workspaces.types.describe_workspace_directories_filter_list.DescribeWorkspaceDirectoriesFilterList"
    ]
    """<p>The filter condition for the WorkSpaces.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeWorkspaceDirectoriesRequest) -> dict:
    out: dict = {}
    if "directory_ids" in value:
        import capo_workspaces.types.directory_id_list

        out["DirectoryIds"] = (
            capo_workspaces.types.directory_id_list._serialize_aws_json_1_1(
                value["directory_ids"]
            )
        )
    if "workspace_directory_names" in value:
        import capo_workspaces.types.workspace_directory_name_list

        out["WorkspaceDirectoryNames"] = (
            capo_workspaces.types.workspace_directory_name_list._serialize_aws_json_1_1(
                value["workspace_directory_names"]
            )
        )
    if "limit" in value:
        out["Limit"] = value["limit"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "filters" in value:
        import capo_workspaces.types.describe_workspace_directories_filter_list

        out["Filters"] = (
            capo_workspaces.types.describe_workspace_directories_filter_list._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeWorkspaceDirectoriesRequest) -> dict:
    out: dict = {}
    if "directory_ids" in value:
        import capo_workspaces.types.directory_id_list

        out["DirectoryIds"] = capo_workspaces.types.directory_id_list._serialize_cbor(
            value["directory_ids"]
        )
    if "workspace_directory_names" in value:
        import capo_workspaces.types.workspace_directory_name_list

        out["WorkspaceDirectoryNames"] = (
            capo_workspaces.types.workspace_directory_name_list._serialize_cbor(
                value["workspace_directory_names"]
            )
        )
    if "limit" in value:
        out["Limit"] = value["limit"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "filters" in value:
        import capo_workspaces.types.describe_workspace_directories_filter_list

        out["Filters"] = (
            capo_workspaces.types.describe_workspace_directories_filter_list._serialize_cbor(
                value["filters"]
            )
        )
    return out
