"""Generated from Smithy shape ``com.amazonaws.quicksight#ListFoldersForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.folders_for_resource_arn_list
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class ListFoldersForResourceResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    folders: NotRequired[
        "capo_quicksight.types.folders_for_resource_arn_list.FoldersForResourceArnList"
    ]
    """<p>A list that contains the Amazon Resource Names (ARNs) of all folders that the resource is a member of.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListFoldersForResourceResponse:
    out: ListFoldersForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Folders") is not None:
        import capo_quicksight.types.folders_for_resource_arn_list

        out["folders"] = (
            capo_quicksight.types.folders_for_resource_arn_list._deserialize_json(
                data["Folders"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
