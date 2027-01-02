"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeWorkspacesPoolsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.pagination_token
    import capo_workspaces.types.workspaces_pools


class DescribeWorkspacesPoolsResult(TypedDict, closed=True):
    workspaces_pools: NotRequired[
        "capo_workspaces.types.workspaces_pools.WorkspacesPools"
    ]
    """<p>Information about the WorkSpaces Pools.</p>"""
    next_token: NotRequired["capo_workspaces.types.pagination_token.PaginationToken"]
    """<p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeWorkspacesPoolsResult:
    out: DescribeWorkspacesPoolsResult = {}  # type: ignore[typeddict-item]
    if data.get("WorkspacesPools") is not None:
        import capo_workspaces.types.workspaces_pools

        out["workspaces_pools"] = (
            capo_workspaces.types.workspaces_pools._deserialize_aws_json_1_1(
                data["WorkspacesPools"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeWorkspacesPoolsResult:
    out: DescribeWorkspacesPoolsResult = {}  # type: ignore[typeddict-item]
    if data.get("WorkspacesPools") is not None:
        import capo_workspaces.types.workspaces_pools

        out["workspaces_pools"] = (
            capo_workspaces.types.workspaces_pools._deserialize_cbor(
                data["WorkspacesPools"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
