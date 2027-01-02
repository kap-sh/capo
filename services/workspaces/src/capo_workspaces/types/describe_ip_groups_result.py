"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeIpGroupsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.pagination_token
    import capo_workspaces.types.workspaces_ip_groups_list


class DescribeIpGroupsResult(TypedDict, closed=True):
    result: NotRequired[
        "capo_workspaces.types.workspaces_ip_groups_list.WorkspacesIpGroupsList"
    ]
    """<p>Information about the IP access control groups.</p>"""
    next_token: NotRequired["capo_workspaces.types.pagination_token.PaginationToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeIpGroupsResult:
    out: DescribeIpGroupsResult = {}  # type: ignore[typeddict-item]
    if data.get("Result") is not None:
        import capo_workspaces.types.workspaces_ip_groups_list

        out["result"] = (
            capo_workspaces.types.workspaces_ip_groups_list._deserialize_aws_json_1_1(
                data["Result"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeIpGroupsResult:
    out: DescribeIpGroupsResult = {}  # type: ignore[typeddict-item]
    if data.get("Result") is not None:
        import capo_workspaces.types.workspaces_ip_groups_list

        out["result"] = (
            capo_workspaces.types.workspaces_ip_groups_list._deserialize_cbor(
                data["Result"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
