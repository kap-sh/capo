"""Generated from Smithy shape ``com.amazonaws.quicksight#DeleteFolderResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.restrictive_resource_id
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class DeleteFolderResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name of the deleted folder.</p>"""
    folder_id: NotRequired[
        "capo_quicksight.types.restrictive_resource_id.RestrictiveResourceId"
    ]
    """<p>The ID of the folder.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteFolderResponse:
    out: DeleteFolderResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("FolderId") is not None:
        out["folder_id"] = data["FolderId"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
