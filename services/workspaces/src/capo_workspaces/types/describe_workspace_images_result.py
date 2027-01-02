"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeWorkspaceImagesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.pagination_token
    import capo_workspaces.types.workspace_image_list


class DescribeWorkspaceImagesResult(TypedDict, closed=True):
    images: NotRequired["capo_workspaces.types.workspace_image_list.WorkspaceImageList"]
    """<p>Information about the images.</p>"""
    next_token: NotRequired["capo_workspaces.types.pagination_token.PaginationToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeWorkspaceImagesResult:
    out: DescribeWorkspaceImagesResult = {}  # type: ignore[typeddict-item]
    if data.get("Images") is not None:
        import capo_workspaces.types.workspace_image_list

        out["images"] = (
            capo_workspaces.types.workspace_image_list._deserialize_aws_json_1_1(
                data["Images"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeWorkspaceImagesResult:
    out: DescribeWorkspaceImagesResult = {}  # type: ignore[typeddict-item]
    if data.get("Images") is not None:
        import capo_workspaces.types.workspace_image_list

        out["images"] = capo_workspaces.types.workspace_image_list._deserialize_cbor(
            data["Images"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
